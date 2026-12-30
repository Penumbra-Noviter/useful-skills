#!/usr/bin/env python3
"""validate_skills.py — project-kickoff 规则正文校验闸门

自身演进规则的一部分（`references/maintainer.md` §自身演进规则）：
修改 skill 后先跑此脚本，再执行后续步骤。

语料范围（2026-12-09 分层后）：`SKILL.md` + `QUICKREF.md` + `references/**/*.md`。
阶段细则从 SKILL.md 下沉到 references/ 后，校验必须跨文件进行——只看 SKILL.md 会漏掉
下沉部分的一切漂移。`REVISIONS.md` / `TO-TICKETS.md` / `TECH_DEBT.md` 不是规则正文，不入语料。

检查项：
1. 常数名定义-引用成对（跨文件语料）
   - 解析「内常数（…）」引用行
   - 每个名称在语料出现 ≥ 2 次（定义处+引用处成对）
   - 至少一个出现位置附近带数值（定义处未丢数值）
2. 交叉引用完整性
   - `（见X）`：无文件限定 → 必须匹配本文件章节标题（步骤号按前缀匹配）
   - `（见 references/x.md §节）` / `（见 SKILL.md §节）` / `references/x.md §节`（裸写亦校验）
     → 目标文件必须存在，节标题必须命中
3. 回声契约双向存在性（跨文件语料）
   - SKILL.md 语料 与 ~/.zcode/agents/*.md 的共享契约词汇须在两侧都存在
     （code-review 四轴名称 ↔ code-review.md；Neat 两阶段术语 ↔ neat.md；
      Implement 工单执行契约 ↔ implement.md）
   - 单侧消失 = 漂移，报错；agent 文件缺失 = 信息性跳过（软检查）
4. skill 唯一权威 ↔ agent 回声（SKILL_AGENT_ECHO，未变）
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

# ~/.zcode/skills 是指向 D:\Deepseek harness\.dsh\skills 的 junction（同一物理文件）。
# 用 home 基路径而非 __file__/cwd：Git Bash 下 cwd 经 junction 后 resolve() 会落到陈旧副本。
# PROJECT_KICKOFF_SKILL_DIR 环境变量可覆盖根目录——仅供 falsify 自测（在临时副本上验证
# 「违反时会变红」），正常使用不要设置。
_ENV_ROOT = os.environ.get("PROJECT_KICKOFF_SKILL_DIR")
SKILL_DIR = (
    Path(_ENV_ROOT) if _ENV_ROOT else Path.home() / ".zcode" / "skills" / "project-kickoff"
)
SKILL_PATH = SKILL_DIR / "SKILL.md"
QUICKREF_PATH = SKILL_DIR / "QUICKREF.md"
REFERENCES_DIR = SKILL_DIR / "references"

# 语料中允许被跨文件引用的文件（用于识别 `xxx.md §节` 形式的引用）
KNOWN_FILES = ("SKILL.md", "QUICKREF.md")


def load_text(path: Path) -> str:
    """读取 UTF-8 文本。"""
    return path.read_text(encoding="utf-8")


def corpus_files() -> list[Path]:
    """返回规则正文语料文件列表（确定性顺序，缺文件时静默跳过由调用方报告）。"""
    files: list[Path] = []
    if SKILL_PATH.is_file():
        files.append(SKILL_PATH)
    if QUICKREF_PATH.is_file():
        files.append(QUICKREF_PATH)
    if REFERENCES_DIR.is_dir():
        files.extend(sorted(p for p in REFERENCES_DIR.glob("*.md") if p.is_file()))
    return files


def load_corpus() -> dict[str, str]:
    """按相对路径 → 文本 载入全部语料。"""
    corpus: dict[str, str] = {}
    for path in corpus_files():
        rel = path.relative_to(SKILL_DIR).as_posix()
        corpus[rel] = load_text(path)
    return corpus


def extract_headers(text: str) -> list[str]:
    """提取章节标题（# 开头行 + 数字编号的加粗条目）。"""
    headers: list[str] = []
    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("#"):
            headers.append(stripped.lstrip("#").strip())
        elif re.match(r"^\d+\.(?:\d+)?\s+\*\*", stripped):
            headers.append(stripped)
    return headers


def check_constant_pairs(corpus: dict[str, str]) -> list[str]:
    """常数名定义-引用成对软检查（跨文件语料）。"""
    errors: list[str] = []
    text = "\n".join(corpus.values())

    ref_pat = re.compile(r"内常数（([^）]+)）")
    all_constants: set[str] = set()
    for match in ref_pat.findall(text):
        for name in re.split(r"[/、]", match):
            # 名称可能在列表行内被折行，去掉内部空白后再计数——
            # 定义处若同样被折行则计数为 0，仍会正确报「缺少定义或引用」。
            name = re.sub(r"\s+", "", name)
            if name:
                all_constants.add(name)

    if not all_constants:
        errors.append("未找到「内常数（…）」引用行，无法执行常数成对检查。")
        return errors

    for name in sorted(all_constants):
        # 名称可能在列表行内被折行、或含拉丁词（research/spike）带的空格——
        # 用「字符间允许任意空白」的模式计数，避免折行/空格差异导致假阳性。
        pattern = re.compile(r"\s*".join(re.escape(ch) for ch in name))
        starts = [m.start() for m in pattern.finditer(text)]
        count = len(starts)

        if count < 2:
            errors.append(
                f"常数「{name}」在语料中出现 {count} 次（< 2），缺少定义或引用。"
            )

        has_numeric = any(
            re.search(r"\d", text[max(0, i - 50): i + len(name) + 50]) for i in starts
        )

        if count >= 2 and not has_numeric:
            errors.append(
                f"常数「{name}」所有出现位置附近均无数值字符，可能缺少定义处数值。"
            )

    return errors


def _step_prefix_match(section: str, headers: list[str]) -> bool:
    """按章节标题匹配节名（含步骤号前缀、双向子串）。"""
    sec = section.strip().strip("「」『』`“”\"'")
    # 引用常带补充说明（如「退出与中止（现场保全…」），只取主标题部分比对
    sec = re.split(r"[（(]", sec)[0].strip()
    if not sec:
        return True  # 只给文件名不给节名时有文件存在性兜底，不报错
    if "<" in sec or ">" in sec:
        return True  # <节> 一类占位符是文档写法，不是真实引用

    sec = re.sub(r"^分支\s*[AB]\s*", "", sec)
    step_m = re.match(r"步骤\s+([\d.]+)", sec)
    if step_m:
        sec = step_m.group(1)

    for h in headers:
        head = h.lstrip()
        if sec in head or head in sec:
            return True
        if re.match(re.escape(sec) + r"[.\s]", head):
            return True
    return False


def _resolve_file_token(token: str) -> str | None:
    """把引用里的文件名片段解析为语料键（references/x.md 或 SKILL.md/QUICKREF.md）。"""
    token = token.strip().strip("`\"'「」")
    m = re.search(r"(references/[\w.\-]+\.md)", token)
    if m:
        return m.group(1)
    for name in KNOWN_FILES:
        if token.startswith(name) or name in token:
            return name
    return None


def _section_block(text: str, section: str) -> str | None:
    """取某节正文（从匹配到的标题行到下一个同级或更高级标题行）。"""
    lines = text.split("\n")
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith("#"):
            continue
        title = stripped.lstrip("#").strip()
        if not _step_prefix_match(section, [title]):
            continue
        level = len(stripped) - len(stripped.lstrip("#"))
        block = [line]
        for nxt in lines[idx + 1:]:
            s = nxt.strip()
            if s.startswith("#"):
                nxt_level = len(s) - len(s.lstrip("#"))
                if nxt_level <= level:
                    break
                block.append(nxt)
            else:
                block.append(nxt)
        return "\n".join(block)
    return None


def _paragraphs(block: str) -> list[str]:
    """把节正文切成「条目段」：空行、列表项起始、标题行都是段落边界（行内折行不算）。"""
    paras: list[str] = []
    current: list[str] = []
    for line in block.split("\n"):
        stripped = line.strip()
        starts_new = (
            not stripped
            or stripped.startswith("#")
            or re.match(r"^[-*+]\s", stripped)
            or re.match(r"^\d+\.\s", stripped)
        )
        if starts_new and current:
            paras.append("\n".join(current))
            current = []
        if stripped:
            current.append(line)
    if current:
        paras.append("\n".join(current))
    return paras


def check_constant_definitions(corpus: dict[str, str]) -> list[str]:
    """常数定义处校验：定位表里的每个常数，其所指章节内须出现名称且同段落带数值。

    只为「名称出现 ≥ 2 次」的检查挡不住真实缺陷：名称可以只活在索引行与内常数列表里，
    定义处整段被删仍会全绿。本检查把「定义处存在且保留数值」变成机械事实。
    数值口径 = 名称所在条目段内出现数字（定义句式常被折行，不强制同一行）。
    """
    errors: list[str] = []
    corpus_text = "\n".join(corpus.values())

    locator_pat = re.compile(
        r"^\|\s*([^|]+?)\s*\|\s*(references/[\w.\-]+\.md|SKILL\.md|QUICKREF\.md)\s*§\s*([^|]+?)\s*\|\s*$",
        re.M,
    )
    locators: list[tuple[str, str, str]] = [
        (m.group(1).strip(), m.group(2).strip(), m.group(3).strip())
        for m in locator_pat.finditer(corpus_text)
        if "定义处" not in m.group(1)
    ]

    if not locators:
        errors.append("未找到常数定位表（references/maintainer.md §常数定位表），无法校验定义处。")
        return errors

    for name, target, section in locators:
        if target not in corpus:
            errors.append(f"常数「{name}」的定位文件「{target}」不存在")
            continue
        block = _section_block(corpus[target], section)
        if block is None:
            errors.append(f"常数「{name}」的定位章节「{target} §{section}」不存在")
            continue

        pattern = re.compile(r"\s*".join(re.escape(ch) for ch in name))
        paras = [p for p in _paragraphs(block) if pattern.search(p)]
        if not paras:
            errors.append(
                f"常数「{name}」在定义处「{target} §{section}」中未出现（定义已丢失或被改名）"
            )
            continue
        if not any(re.search(r"\d", p) for p in paras):
            errors.append(
                f"常数「{name}」在定义处「{target} §{section}」所在段落内无数字（数值丢失）"
            )

    # 内常数列表与定位表必须一一对应：列表里有、定位表没有 → 新常数没写定义处
    declared: set[str] = set()
    for match in re.findall(r"内常数（([^）]+)）", corpus_text):
        for raw in re.split(r"[/、]", match):
            name = re.sub(r"\s+", "", raw)
            if name and re.search(r"[\w\u4e00-\u9fff]", name):
                declared.add(name)
    located = {re.sub(r"\s+", "", n) for n, _, _ in locators}
    for name in sorted(declared - located):
        errors.append(f"常数「{name}」在「内常数（…）」列表中声明，但定位表里没有定义处（请补一行）")

    return errors


#: 不可减免的工序结构：这些标记被删/改名 = 模型可重新把流程读成"可选"。
#: 2026-12-31 事故后加入：此前删掉硬规则、把「全自动」改回「直接推进」也不会变红。
NON_NEGOTIABLE_MARKERS: dict[str, tuple[str, ...]] = {
    "SKILL.md": (
        "硬规则（阻断式", "全自动", "确认节奏", "批次清单",
        "首个实现 commit", "范围收缩", "真实产物", "kickoff-gate",
    ),
    "references/preflight.md": ("## 路由判据", "## 批次清单", "kickoff-gate"),
    "references/wave-execution.md": ("验证单元纪律", "真实产物", "kickoff-gate"),
    "references/review-and-build.md": ("独立复核的触发", "工序三问", "评审前清理", "真实产物", "kickoff-gate"),
    "references/closeout.md": ("check-manifest.py", "工序证据", "真实产物", "kickoff-gate"),
    "QUICKREF.md": ("没有清单 = 没有完成门", "真实产物", "kickoff-gate"),
}


def check_non_negotiable(corpus: dict[str, str]) -> list[str]:
    """工序硬规则结构检查：关键标记缺失 = 流程又变成可跳过。"""
    errors: list[str] = []
    for rel, markers in NON_NEGOTIABLE_MARKERS.items():
        text = corpus.get(rel)
        if text is None:
            errors.append(f"硬规则结构缺失：语料里没有 {rel}")
            continue
        for marker in markers:
            if marker not in text:
                errors.append(f"硬规则结构缺失：{rel} 缺少「{marker}」")
    return errors


def check_cross_references(corpus: dict[str, str]) -> list[str]:
    """交叉引用完整性检查（本文件内 + 跨文件）。"""
    errors: list[str] = []
    headers_by_file = {rel: extract_headers(text) for rel, text in corpus.items()}

    # 形式 A：（见X）—— X 可为本文件节名或「文件 §节」
    paren_ref_pat = re.compile(r"（见([^）]+)）")
    # 形式 B：裸写 references/x.md §节（文件名是否被反引号包裹皆可；
    # 反引号包裹形如「`references/x.md` §2.1」是最常见的写法，必须容忍中间的反引号与空格）
    file_ref_pat = re.compile(
        r"(references/[\w.\-]+\.md|SKILL\.md|QUICKREF\.md)\s*`?\s*(?:§|#)\s*`?\s*([^\s，。；）`]+)"
    )

    for rel, text in corpus.items():
        local_headers = headers_by_file[rel]

        for raw in paren_ref_pat.findall(text):
            ref = raw.strip()
            if ref in ("下", "同上"):
                continue

            target = _resolve_file_token(ref) if ("§" in ref or ".md" in ref) else None
            if target is None:
                # 本文件内引用（可带「步骤 4.5/5.5」这类组合）
                sub_refs = [ref]
                if "/" in ref:
                    parts = ref.split("/")
                    first = parts[0].strip()
                    m = re.match(r"^(.*?)(\d[\d.]*)$", first)
                    if m:
                        prefix = m.group(1)
                        sub_refs = [
                            p.strip() if p.strip().startswith(prefix.rstrip()) else prefix + p.strip()
                            for p in parts
                        ]
                for sub in sub_refs:
                    if not _step_prefix_match(sub, local_headers):
                        errors.append(
                            f"[{rel}] 引用「{sub}」未找到对应章节标题"
                        )
                continue

            # 跨文件引用
            if target not in headers_by_file:
                errors.append(f"[{rel}] 引用文件「{target}」不存在于语料中")
                continue
            section = ref.split("§", 1)[1] if "§" in ref else re.sub(
                re.escape(target), "", ref, count=1
            )
            if not _step_prefix_match(section, headers_by_file[target]):
                errors.append(
                    f"[{rel}] 跨文件引用「{target} §{section.strip()}」未找到对应章节标题"
                )

        for target, section in file_ref_pat.findall(text):
            if "<" in target or ">" in target:
                continue  # 占位符写法（references/<file>.md），不是真实引用
            if target not in headers_by_file:
                errors.append(f"[{rel}] 引用文件「{target}」不存在于语料中")
                continue
            if not _step_prefix_match(section, headers_by_file[target]):
                errors.append(
                    f"[{rel}] 跨文件引用「{target} §{section}」未找到对应章节标题"
                )

    return errors


# 子智能体提示词目录：`~/.zcode/agents/*.md` 是回声契约的另一侧。
# skill 侧复述子智能体自身协议（四轴审核、两阶段清场、工单执行契约）——
# 回声文本保留（自包含 vs DRY 的既定取舍），用本检查兜住单边漂移。
AGENTS_DIR = Path.home() / ".zcode" / "agents"

ECHO_CONTRACTS: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    ("code-review 四轴审核", "code-review.md",
     ("Standards", "Spec", "Falsify", "Architecture")),
    ("Neat 两阶段清场", "neat.md", ("预览", "清场")),
    ("Implement 工单执行契约", "implement.md",
     ("本工单范围测试", "三轴自审", "真实运行验证", "覆盖率")),
)

SKILL_AGENT_ECHO: tuple[tuple[str, Path, str, tuple[str, ...]], ...] = (
    (
        "code-review 评审契约（单源）",
        Path.home() / ".zcode" / "skills" / "code-review" / "SKILL.md",
        "code-review.md",
        (
            "manifest", "coverage", "credibility gate", "remove pass",
            "line anchoring", "negative checklist", "silent failure",
            "zero findings", "LARGE_CHANGESET", "单轴",
        ),
    ),
)


def check_skill_agent_echo() -> tuple[list[str], list[str]]:
    """skill 唯一权威 ↔ agent 回声的单源契约检查（校验两侧同源，不校验内容优劣）。"""
    errors: list[str] = []
    notes: list[str] = []

    for contract_name, skill_path, agent_file, terms in SKILL_AGENT_ECHO:
        if not skill_path.is_file():
            errors.append(f"单源契约「{contract_name}」：未找到唯一权威文件 {skill_path}")
            continue
        agent_path = AGENTS_DIR / agent_file
        if not agent_path.is_file():
            errors.append(f"单源契约「{contract_name}」：未找到 agent 回声文件 {agent_path}")
            continue

        skill_text = load_text(skill_path).lower()
        agent_text = load_text(agent_path).lower()
        for term in terms:
            in_skill = term.lower() in skill_text
            in_agent = term.lower() in agent_text
            if in_skill and not in_agent:
                errors.append(
                    f"单源契约「{contract_name}」：词汇「{term}」在 {agent_file} 中"
                    f"已消失（{skill_path.name} 仍持有，单边漂移）"
                )
            elif in_agent and not in_skill:
                errors.append(
                    f"单源契约「{contract_name}」：词汇「{term}」在 {skill_path.name} 中"
                    f"已消失（{agent_file} 仍持有，单边漂移）"
                )

    return errors, notes


def check_echo_contracts(corpus: dict[str, str]) -> tuple[list[str], list[str]]:
    """回声契约双向存在性检查（语料侧）。"""
    errors: list[str] = []
    notes: list[str] = []
    text = "\n".join(corpus.values())

    for contract_name, agent_file, terms in ECHO_CONTRACTS:
        agent_path = AGENTS_DIR / agent_file
        if not agent_path.is_file():
            notes.append(
                f"回声契约「{contract_name}」：未找到 {agent_path}，跳过该契约检查"
            )
            continue

        agent_text = load_text(agent_path)
        for term in terms:
            in_skill = term in text
            in_agent = term in agent_text
            if in_skill and not in_agent:
                errors.append(
                    f"回声契约「{contract_name}」：词汇「{term}」在 {agent_file} "
                    f"中已消失（skill 语料仍在引用，单边漂移）"
                )
            elif in_agent and not in_skill:
                errors.append(
                    f"回声契约「{contract_name}」：词汇「{term}」在 skill 语料中已消失"
                    f"（{agent_file} 仍在定义，单边漂移）"
                )

    return errors, notes


def main() -> int:
    if not SKILL_PATH.is_file():
        print(f"❌ {SKILL_PATH} 不存在", file=sys.stderr)
        return 1

    corpus = load_corpus()
    if not corpus:
        print("❌ 语料为空", file=sys.stderr)
        return 1

    print(f"语料 {len(corpus)} 个文件 / "
          f"{sum(len(t.splitlines()) for t in corpus.values())} 行：")
    for rel, text in corpus.items():
        print(f"  - {rel} ({len(text.encode('utf-8'))} B / {len(text.splitlines())} 行)")

    errors: list[str] = []
    notes: list[str] = []
    errors.extend(check_constant_pairs(corpus))
    errors.extend(check_constant_definitions(corpus))
    errors.extend(check_cross_references(corpus))
    errors.extend(check_non_negotiable(corpus))
    echo_errors, echo_notes = check_echo_contracts(corpus)
    errors.extend(echo_errors)
    notes.extend(echo_notes)

    contract_errors, _ = check_skill_agent_echo()
    errors.extend(contract_errors)

    for note in notes:
        print(f"  ↪ {note}")

    if errors:
        print(f"❌ 发现 {len(errors)} 个问题：")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("✅ 全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
