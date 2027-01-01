#!/usr/bin/env python3
"""仓库级技能校验门禁。

用法：
    python scripts/validate_repo.py            # 校验工作树
    python scripts/validate_repo.py --staged   # 校验 Git index（pre-commit 使用）

覆盖 frontmatter 严格解析、调用策略双通道一致性、目录/声明名一致与兼容别名、
跨宿主目录描述上限（ZCode 每行 250 字 / dsh 500 字）、嵌套模块相对路径、
SKILL_MAP 登记与删除残留。
"""

from __future__ import annotations

import argparse
import posixpath
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"^---\r?\n(.*?)\r?\n---", re.S)
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PATH_TOKEN_RE = re.compile(r"`((?:\.\./)*(?:references|scripts)/[^`\s]+)`")
CATALOG_DESCRIPTION_MAX = 250
ALIASES = frozenset({("nature-proposal-writer", "researchwrite")})
SKILL_MAP_HISTORY_HEADING = "## 相对旧版的变更"
DELETION_REGISTRIES = (
    "ask-matt/SKILL.md",
    "README.md",
    "SKILL_MAP.md",
    "PROVENANCE.md",
    "skill-ecosystem.md",
    "evals/routing/cases.tsv",
)
ROUTING_DOCS = ("ask-matt/SKILL.md", "README.md")


def _git(*args: str, check: bool = True) -> str:
    proc = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if check and proc.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {proc.stderr.strip()}")
    return proc.stdout


class RepoState:
    """读取 Git index 或工作树中的受管理文件（忽略外部安装项）。"""

    def __init__(self, staged: bool) -> None:
        self.staged = staged
        tracked = [p for p in _git("ls-files", "-z").split("\0") if p]
        if staged:
            self.paths = set(tracked)
        else:
            others = [p for p in _git("ls-files", "--others", "--exclude-standard", "-z").split("\0") if p]
            self.paths = set(tracked) | set(others)

    def exists(self, path: str) -> bool:
        return path in self.paths

    def read(self, path: str) -> str:
        if self.staged:
            text = _git("show", f":{path}")
        else:
            text = (ROOT / path).read_text(encoding="utf-8")
        return text.lstrip("\ufeff")


def _deleted_top_level_slugs() -> list[str]:
    output = _git("diff", "--cached", "--name-status", "--diff-filter=DR")
    slugs: set[str] = set()
    for line in output.splitlines():
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        old = parts[1]
        m = re.fullmatch(r"([^/]+)/SKILL\.md", old)
        if m:
            slugs.add(m.group(1))
    return sorted(slugs)


def _skill_map_active(text: str) -> str:
    marker = text.find(SKILL_MAP_HISTORY_HEADING)
    return text[:marker] if marker != -1 else text


def _boundary_re(slug: str) -> re.Pattern[str]:
    return re.compile(rf"(?<![\w-]){re.escape(slug)}(?![\w-])")


def _mentions_slug(doc: str, text: str, slug: str) -> bool:
    if doc.endswith(".tsv"):
        for line in text.splitlines():
            parts = line.split("\t")
            if len(parts) >= 3 and slug in re.split(r"[>|]", parts[2]):
                return True
        return False
    if doc == "SKILL_MAP.md":
        text = _skill_map_active(text)
    escaped = re.escape(slug)
    patterns = (
        rf"`/?{escaped}`",
        rf"\*\*`?/?{escaped}`?\*\*",
        rf"^#{{1,6}}\s+.*(?<![\w-]){escaped}(?![\w-])",
    )
    return any(re.search(pattern, text, re.M) for pattern in patterns)


def _load_frontmatter(rel: str, text: str, errors: list[str]) -> dict | None:
    match = FRONTMATTER_RE.match(text)
    if not match:
        errors.append(f"{rel}: 缺少 YAML frontmatter")
        return None
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        first = " ".join(str(exc).splitlines())
        errors.append(f"{rel}: frontmatter 严格 YAML 解析失败：{first}")
        return None
    if not isinstance(data, dict):
        errors.append(f"{rel}: frontmatter 顶层必须是 mapping")
        return None
    return data


def _yaml_implicit_allowed(rel: str, state: RepoState, errors: list[str]) -> bool | None:
    if not state.exists(rel):
        return True
    try:
        data = yaml.safe_load(state.read(rel))
    except yaml.YAMLError as exc:
        first = " ".join(str(exc).splitlines())
        errors.append(f"{rel}: YAML 解析失败：{first}")
        return None
    if data is None:
        data = {}
    if not isinstance(data, dict):
        errors.append(f"{rel}: 顶层必须是 mapping")
        return None
    policy = data.get("policy")
    if policy is None:
        return True
    if not isinstance(policy, dict):
        errors.append(f"{rel}: policy 必须是 mapping")
        return None
    value = policy.get("allow_implicit_invocation")
    if value is None:
        return True
    if not isinstance(value, bool):
        errors.append(f"{rel}: policy.allow_implicit_invocation 必须是 bool")
        return None
    return value


def validate(state: RepoState, deleted_slugs: list[str] | tuple[str, ...] = ()) -> list[str]:
    errors: list[str] = []
    docs = sorted(p for p in state.paths if p.endswith("/SKILL.md"))
    top_docs = [p for p in docs if p.count("/") == 1]
    parsed: dict[str, dict] = {}

    for rel in docs:
        data = _load_frontmatter(rel, state.read(rel), errors)
        if data is None:
            continue
        parsed[rel] = data
        desc = data.get("description")
        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"{rel}: description 缺失或为空")
        name = data.get("name")
        if not isinstance(name, str) or not KEBAB_RE.fullmatch(name):
            errors.append(f"{rel}: name 必须是 kebab-case，实际为 {name!r}")

    top_slugs = {p.split("/")[0] for p in top_docs}

    for rel in top_docs:
        slug = rel.split("/")[0]
        data = parsed.get(rel)
        if data is None:
            continue
        name = data.get("name")
        if isinstance(name, str) and name != slug:
            if (slug, name) in ALIASES:
                for doc in ROUTING_DOCS:
                    if state.exists(doc) and not _boundary_re(name).search(state.read(doc)):
                        errors.append(f"{rel}: 兼容名 {name!r} 未在 {doc} 中写明")
            else:
                errors.append(
                    f"{rel}: frontmatter name {name!r} 与目录 {slug!r} 不一致（兼容别名需入白名单并写明调用名）"
                )

        disable = data.get("disable-model-invocation")
        if disable is not None and not isinstance(disable, bool):
            errors.append(f"{rel}: disable-model-invocation 必须是 bool")
        skill_allowed = disable is not True
        yaml_rel = f"{slug}/agents/openai.yaml"
        yaml_allowed = _yaml_implicit_allowed(yaml_rel, state, errors)
        if yaml_allowed is not None and skill_allowed != yaml_allowed:
            errors.append(
                f"{slug}: 调用策略不一致：SKILL.md 禁止隐式={disable is True}，"
                f"agents/openai.yaml 允许隐式={yaml_allowed}"
            )

        desc = data.get("description")
        when = data.get("when_to_use")
        if when is not None and not isinstance(when, str):
            errors.append(f"{rel}: when_to_use 必须是字符串")
        if isinstance(desc, str):
            normalized = re.sub(r"\s+", " ", desc).strip()
            if len(normalized) > CATALOG_DESCRIPTION_MAX:
                errors.append(
                    f"{rel}: description 规范化后 {len(normalized)} 字，"
                    f"超过跨宿主目录上限 {CATALOG_DESCRIPTION_MAX}"
                    f"（ZCode 行截断；dsh 500；Codex 默认省略描述）"
                )
            elif isinstance(when, str) and when.strip():
                when_norm = re.sub(r"\s+", " ", when).strip()
                line = f"{normalized} - {when_norm}"
                rendered = line if len(line) <= CATALOG_DESCRIPTION_MAX else line[: CATALOG_DESCRIPTION_MAX - 1] + "..."
                if not rendered.startswith(normalized):
                    errors.append(
                        f"{rel}: ZCode 目录行（description + when_to_use）超过 "
                        f"{CATALOG_DESCRIPTION_MAX} 字并截断 description；请缩短 description 或 when_to_use"
                    )

    for rel in docs:
        if rel.count("/") < 2:
            continue
        text = state.read(rel)
        for token in PATH_TOKEN_RE.findall(text):
            if any(ch in token for ch in "*<>" ):
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), token))
            if not state.exists(target):
                errors.append(f"{rel}: 相对路径 `{token}` 目标不存在（解析为 {target}）")

    if state.exists("SKILL_MAP.md"):
        skill_map = _skill_map_active(state.read("SKILL_MAP.md"))
        for slug in sorted(top_slugs):
            if not _boundary_re(slug).search(skill_map):
                errors.append(f"SKILL_MAP.md: 缺少当前顶层技能 {slug!r} 的登记")

    for slug in deleted_slugs:
        for doc in DELETION_REGISTRIES:
            if not state.exists(doc):
                continue
            if _mentions_slug(doc, state.read(doc), slug):
                errors.append(f"{doc}: 已删除技能 {slug!r} 仍有残留引用")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true", help="校验 Git index（pre-commit）")
    args = parser.parse_args(argv)
    state = RepoState(staged=args.staged)
    deleted = _deleted_top_level_slugs() if args.staged else []
    errors = validate(state, deleted)
    docs = [p for p in state.paths if p.endswith("/SKILL.md")]
    top_docs = [p for p in docs if p.count("/") == 1]
    if errors:
        print(f"❌ 技能仓库校验失败（{len(errors)} 项）：")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"✅ 技能仓库校验通过（{len(docs)} 个 SKILL.md，{len(top_docs)} 个顶层技能）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
