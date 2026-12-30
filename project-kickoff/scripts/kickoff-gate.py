#!/usr/bin/env python3
"""kickoff-gate.py — project-kickoff 运行时门禁：路由、清单生命周期、证据结构、收尾门。

把原本散在文字约束和两个独立脚本里的检查收敛成一个可被 pre-commit / CI 调用的入口：

  route   按客观事实判定 direct / batch；`--enforce` 下 batch 缺清单直接失败。
  record  运行验证命令并落证据收据（命令、退出码、工作树指纹、输出摘要）。
  check   按阶段校验清单：plan / execute / review / closeout。

设计约束：
- 路由只声称能由 git/文件事实判定的部分；可独立验收的改动数、不可回退等语义事实由
  调用方用显式 flag 提供，不把猜测写成事实。
- 证据收据由脚本运行命令生成，不接受手写“已验证”；收据绑定工作树指纹，代码变化后
  旧收据自动失效。
- 收尾门 fail-closed：缺清单、缺 STATUS、缺证据、证据过期、`## 验证` 仍为占位符，
  任一命中都返回非零退出码。

用法：
  python scripts/kickoff-gate.py route --repo . --base origin/main --enforce
  python scripts/kickoff-gate.py record .scratch/foo/batch.md --ticket T-01 -- python -m pytest -q
  python scripts/kickoff-gate.py check .scratch/foo/batch.md --stage review
  python scripts/kickoff-gate.py check .scratch/foo/batch.md --stage closeout

退出码：0 通过；1 门禁失败；2 用法错误或运行环境不可用。
"""

from __future__ import annotations

import argparse
import fnmatch
import functools
import hashlib
import importlib.util
import json
import os
import re
import secrets
import subprocess
import sys
import tempfile
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

__all__ = [
    "EVIDENCE_SCHEMA",
    "DEFAULT_CONTRACT_GLOBS",
    "STAGES",
    "GateError",
    "route_decision",
    "check_stage",
    "record_evidence",
    "worktree_fingerprint",
]

EVIDENCE_SCHEMA = "kickoff-evidence/v1"
STAGES = ("plan", "execute", "review", "closeout")

# 默认只覆盖低误报的公共契约/数据迁移路径；项目可用 .kickoff.json 的
# {"contract_globs": [...]} 覆盖，或用 --contract-glob 追加。
DEFAULT_CONTRACT_GLOBS = (
    "**/openapi*.json",
    "**/openapi*.yaml",
    "**/openapi*.yml",
    "**/swagger*.json",
    "**/swagger*.yaml",
    "**/swagger*.yml",
    "**/*.proto",
    "**/proto/**",
    "**/migrations/**",
    "**/alembic/versions/**",
    "**/contracts/**",
)

_MODULE_ROOTS = frozenset({"src", "lib", "packages", "apps", "services", "modules", "pkg"})
_STATUS_TERMINAL = frozenset({"DONE", "DONE_WITH_CONCERNS"})


class GateError(RuntimeError):
    """门禁运行环境或输入不合法。"""


# ---------------------------------------------------------------------------
# 通用工具
# ---------------------------------------------------------------------------


def _read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise GateError(f"无法读取 {path}: {exc}") from exc


@functools.lru_cache(maxsize=None)
def _sibling(filename: str, module_name: str):
    path = Path(__file__).resolve().with_name(filename)
    if not path.is_file():
        raise GateError(f"缺少同目录脚本 {path}")
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise GateError(f"无法加载 {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _check_manifest_module():
    return _sibling("check-manifest.py", "kickoff_check_manifest")


def _check_complete_module():
    return _sibling("check-complete.py", "kickoff_check_complete")


def _git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if check and proc.returncode != 0:
        detail = (proc.stderr or proc.stdout).strip()
        raise GateError(f"git {' '.join(args)} 失败: {detail or '退出码 ' + str(proc.returncode)}")
    return proc


def resolve_repo(repo: str | Path | None = None, manifest: Path | None = None) -> Path:
    """解析并返回 git 仓库根目录；manifest 位于子目录时从其所在位置向上找。"""
    if repo:
        start = Path(repo).expanduser().resolve()
    elif manifest:
        start = manifest.resolve().parent
    else:
        start = Path.cwd()
    if start.is_file():
        start = start.parent
    proc = _git(start, "rev-parse", "--show-toplevel", check=False)
    if proc.returncode != 0:
        raise GateError(f"{start} 不在 git 仓库内: {(proc.stderr or proc.stdout).strip()}")
    return Path(proc.stdout.strip()).resolve()


def _section(text: str, title: str) -> str | None:
    """取 Markdown `## <title>` 节正文；找不到返回 None。"""
    lines = text.splitlines()
    start = None
    for idx, line in enumerate(lines):
        if line.strip() == f"## {title}":
            start = idx + 1
            break
    if start is None:
        return None
    body: list[str] = []
    for line in lines[start:]:
        if line.startswith("## "):
            break
        body.append(line)
    return "\n".join(body)


def _extract_baseline_commit(text: str) -> str | None:
    """从清单 `## 基线` 取第一个 7-40 位十六进制 commit SHA。"""
    section = _section(text, "基线") or ""
    match = re.search(r"\b[0-9a-fA-F]{7,40}\b", section)
    return match.group(0) if match else None


def _norm_rel(value: str | Path) -> str:
    text = str(value).replace("\\", "/")
    while text.startswith("./"):
        text = text[2:]
    return text.rstrip("/")


def _path_matches(path: str, pattern: str) -> bool:
    """git 路径（正斜杠）对 glob 匹配；容忍模式开头的 **/。"""
    if fnmatch.fnmatchcase(path, pattern):
        return True
    if pattern.startswith("**/") and fnmatch.fnmatchcase(path, pattern[3:]):
        return True
    return False


def _module_of(path: str) -> str:
    parts = path.split("/")
    if len(parts) <= 1:
        return "."
    if parts[0] in _MODULE_ROOTS and len(parts) >= 3:
        return "/".join(parts[:2])
    return parts[0]


def _contract_globs(repo: Path, extra: tuple[str, ...] = ()) -> tuple[str, ...]:
    """读取项目 `.kickoff.json` 的可选 contract_globs，并追加 CLI 参数。"""
    config_path = repo / ".kickoff.json"
    patterns = list(DEFAULT_CONTRACT_GLOBS)
    if config_path.is_file():
        try:
            data = json.loads(_read_text(config_path))
        except json.JSONDecodeError as exc:
            raise GateError(f"{config_path} 不是有效 JSON: {exc}") from exc
        configured = data.get("contract_globs") if isinstance(data, dict) else None
        if configured is not None:
            if not isinstance(configured, list) or not all(isinstance(p, str) for p in configured):
                raise GateError(f"{config_path} 的 contract_globs 必须是字符串列表")
            patterns = list(configured)
    patterns.extend(extra)
    return tuple(patterns)


def _changed_files(repo: Path, base: str) -> tuple[str, list[str]]:
    """返回 (解析后的基线 SHA, 基线到当前工作树的变更文件)。"""
    resolved = _git(repo, "rev-parse", "--verify", f"{base}^{{commit}}").stdout.strip()
    tracked_proc = _git(repo, "diff", "--name-only", "-z", resolved, "--")
    untracked_proc = _git(repo, "ls-files", "--others", "--exclude-standard", "-z")
    files: set[str] = set()
    for proc in (tracked_proc, untracked_proc):
        for item in proc.stdout.split("\0"):
            if item:
                files.add(_norm_rel(item))
    return resolved, sorted(files)


# ---------------------------------------------------------------------------
# 路由
# ---------------------------------------------------------------------------


def route_decision(
    repo: str | Path | None = None,
    *,
    base: str | None = None,
    manifest: str | Path | None = None,
    independent_changes: int = 1,
    irreversible: bool = False,
    cross_session: bool = False,
    extra_contract_globs: tuple[str, ...] = (),
) -> dict:
    """按 git/文件事实与显式 flag 判定 direct / batch。

    不可由文件事实推断的标准（独立验收改动数、可回退性、跨会话恢复）必须由调用方
    通过参数提供；未提供时不会假装它们已被检查。
    """
    manifest_path: Path | None = None
    manifest_text: str | None = None
    repo_root = resolve_repo(repo, Path(manifest) if manifest else None)

    if manifest:
        manifest_path = Path(manifest).expanduser().resolve()
        if not manifest_path.is_file():
            raise GateError(f"清单不存在: {manifest_path}")
        manifest_text = _read_text(manifest_path)
        if base is None:
            base = _extract_baseline_commit(manifest_text)
            if not base:
                raise GateError("清单 `## 基线` 未找到 commit SHA；请传 --base")

    if base is None:
        base = os.environ.get("KICKOFF_BASE") or "HEAD"

    resolved_base, files = _changed_files(repo_root, base)
    modules = sorted({_module_of(path) for path in files})
    patterns = _contract_globs(repo_root, tuple(extra_contract_globs))
    contract_hits = sorted(
        path for path in files if any(_path_matches(path, pat) for pat in patterns)
    )

    reasons: list[str] = []
    if manifest_path is not None:
        reasons.append("批次清单存在")
    if len(modules) > 1:
        reasons.append(f"跨模块：{', '.join(modules)}")
    if contract_hits:
        reasons.append(f"触及契约/迁移候选路径：{', '.join(contract_hits)}")
    if independent_changes > 1:
        reasons.append(f"可独立验收的改动多于一个：{independent_changes}")
    if irreversible:
        reasons.append("失败不可局部回退")
    if cross_session:
        reasons.append("需要跨会话/跨人恢复")

    return {
        "schema": "kickoff-route/v1",
        "decision": "batch" if reasons else "direct",
        "reasons": reasons,
        "base": resolved_base,
        "changed_files": files,
        "modules": modules,
        "contract_hits": contract_hits,
        "manifest": str(manifest_path) if manifest_path else None,
    }


# ---------------------------------------------------------------------------
# 证据
# ---------------------------------------------------------------------------


def _exclude_for_manifest(repo: Path, manifest_path: Path) -> list[str]:
    """计算工作树指纹时排除清单自身与证据目录。"""
    excludes: list[str] = []
    candidates = [manifest_path, manifest_path.parent / "evidence"]
    for item in candidates:
        try:
            rel = os.path.relpath(item.resolve(), repo)
        except ValueError:
            continue
        rel_norm = _norm_rel(rel)
        if rel_norm and not rel_norm.startswith(".."):
            excludes.append(rel_norm)
    return excludes


def worktree_fingerprint(repo: str | Path, excludes: tuple[str, ...] | list[str] = ()) -> str:
    """对当前工作树内容取 SHA-256；忽略 .gitignore 忽略项与指定排除路径。"""
    root = resolve_repo(repo)
    proc = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        capture_output=True,
    )
    if proc.returncode != 0:
        detail = proc.stderr.decode("utf-8", "replace").strip()
        raise GateError(f"无法列出工作树文件: {detail}")
    excluded = tuple(_norm_rel(p) for p in excludes if _norm_rel(p))
    names = sorted({_norm_rel(p.decode("utf-8", "replace")) for p in proc.stdout.split(b"\0") if p})
    digest = hashlib.sha256()
    for rel in names:
        if any(rel == ex or rel.startswith(ex + "/") for ex in excluded):
            continue
        path = root / rel
        digest.update(rel.encode("utf-8", "surrogateescape"))
        digest.update(b"\0")
        try:
            if path.is_file():
                data = path.read_bytes()
                digest.update(b"F")
            elif path.exists():
                data = b"<non-file>"
                digest.update(b"D")
            else:
                data = b"<deleted>"
                digest.update(b"M")
        except OSError as exc:
            data = f"<unreadable:{exc}>".encode("utf-8", "replace")
            digest.update(b"E")
        digest.update(hashlib.sha256(data).digest())
    return "sha256:" + digest.hexdigest()


def _evidence_dir(manifest_path: Path) -> Path:
    return manifest_path.parent / "evidence"


def _evidence_file(manifest_path: Path, ticket: str) -> Path:
    if not re.fullmatch(r"T-[A-Za-z0-9-]+", ticket):
        raise GateError(f"非法工单号: {ticket!r}")
    return _evidence_dir(manifest_path) / f"{ticket}.jsonl"


def _manifest_tickets(manifest_path: Path) -> dict[str, str]:
    cm = _check_manifest_module()
    text = _read_text(manifest_path)
    section = _section(text, "工单") or ""
    tickets, errors = cm.parse_ticket_rows(section)
    if errors:
        raise GateError("清单工单节不合法：" + "；".join(errors))
    return tickets


def record_evidence(
    manifest_path: str | Path,
    ticket: str,
    command: list[str],
    *,
    repo: str | Path | None = None,
    cwd: str | Path | None = None,
    timeout: float | None = None,
    note: str | None = None,
) -> tuple[dict, Path]:
    """运行验证命令并追加证据收据；命令非零退出也会记录，但不会被收尾门接受。"""
    manifest = Path(manifest_path).expanduser().resolve()
    if not manifest.is_file():
        raise GateError(f"清单不存在: {manifest}")
    tickets = _manifest_tickets(manifest)
    if ticket not in tickets:
        raise GateError(f"工单 {ticket} 不在清单 `## 工单` 中")
    if not command:
        raise GateError("record 缺少要运行的命令；用法: record <manifest> --ticket T-01 -- <command...>")

    repo_root = resolve_repo(repo, manifest)
    run_cwd = repo_root
    if cwd:
        candidate = Path(cwd)
        run_cwd = (candidate if candidate.is_absolute() else repo_root / candidate).resolve()
        if not run_cwd.is_dir():
            raise GateError(f"运行目录不存在: {run_cwd}")

    excludes = _exclude_for_manifest(repo_root, manifest)
    fingerprint_before = worktree_fingerprint(repo_root, excludes)
    started_at = datetime.now(timezone.utc).isoformat()
    started = time.monotonic()
    timed_out = False
    try:
        proc = subprocess.run(
            command,
            cwd=str(run_cwd),
            capture_output=True,
            timeout=timeout,
        )
        exit_code = proc.returncode
        stdout_bytes = proc.stdout
        stderr_bytes = proc.stderr
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        exit_code = 124
        stdout_bytes = exc.stdout or b""
        stderr_bytes = (exc.stderr or b"") + b"\n<timeout>"
    except FileNotFoundError as exc:
        raise GateError(f"命令无法启动: {exc}") from exc
    duration_ms = int((time.monotonic() - started) * 1000)
    fingerprint_after = worktree_fingerprint(repo_root, excludes)
    head_proc = _git(repo_root, "rev-parse", "HEAD", check=False)
    git_head = head_proc.stdout.strip() if head_proc.returncode == 0 else None

    def _decode(data: bytes) -> str:
        return data.decode("utf-8", "replace")

    record = {
        "schema": EVIDENCE_SCHEMA,
        "record_id": f"{int(time.time() * 1000)}-{uuid.uuid4().hex[:8]}",
        "ticket": ticket,
        "command": list(command),
        "command_display": " ".join(command),
        "cwd": str(run_cwd),
        "exit_code": exit_code,
        "started_at": started_at,
        "duration_ms": duration_ms,
        "timed_out": timed_out,
        "git_head": git_head,
        "worktree_fingerprint_before": fingerprint_before,
        "worktree_fingerprint": fingerprint_after,
        "stdout_sha256": hashlib.sha256(stdout_bytes).hexdigest(),
        "stderr_sha256": hashlib.sha256(stderr_bytes).hexdigest(),
        "stdout_tail": _decode(stdout_bytes)[-4000:],
        "stderr_tail": _decode(stderr_bytes)[-4000:],
        "note": note or "",
    }
    target = _evidence_file(manifest, ticket)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record, target


def _load_evidence_records(manifest_path: Path, ticket: str) -> tuple[list[dict], list[str]]:
    path = _evidence_file(manifest_path, ticket)
    if not path.is_file():
        return [], [f"缺少证据记录: {path}（用 kickoff-gate.py record ... 生成）"]
    records: list[dict] = []
    errors: list[str] = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}:{lineno} 不是有效 JSON: {exc}")
            continue
        if not isinstance(record, dict):
            errors.append(f"{path.name}:{lineno} 不是 JSON 对象")
            continue
        records.append(record)
    return records, errors


def _evidence_errors(manifest_path: Path, tickets: list[str], current_fp: str) -> list[str]:
    errors: list[str] = []
    for ticket in tickets:
        records, parse_errors = _load_evidence_records(manifest_path, ticket)
        errors.extend(parse_errors)
        if not records:
            if not parse_errors:
                errors.append(f"工单 {ticket} 的证据文件为空")
            continue
        valid = [
            r
            for r in records
            if r.get("schema") == EVIDENCE_SCHEMA
            and r.get("exit_code") == 0
            and not r.get("timed_out")
            and r.get("worktree_fingerprint") == current_fp
            and r.get("worktree_fingerprint_before") == current_fp
        ]
        if valid:
            continue
        passed_stale = [
            r
            for r in records
            if r.get("schema") == EVIDENCE_SCHEMA
            and r.get("exit_code") == 0
            and not r.get("timed_out")
        ]
        if passed_stale:
            errors.append(
                f"工单 {ticket} 的证据已过期：工作树已变化，请重新 record 后再标记完成"
            )
        else:
            errors.append(f"工单 {ticket} 没有退出码为 0 且未超时的证据收据")
    return errors


# ---------------------------------------------------------------------------
# 清单生命周期与收尾门
# ---------------------------------------------------------------------------


def _validate_statuses(text: str, tickets: dict[str, str], *, require_all: bool) -> tuple[list[str], dict[str, str]]:
    cc = _check_complete_module()
    tokens = cc.parse_status_tokens(text)
    errors: list[str] = []
    states: dict[str, str] = {}
    for line, state, tid, comment in tokens:
        line = line.strip()
        if state not in cc.ALL_STATES:
            errors.append(f"未知状态: {line}")
            continue
        if state == "DONE_WITH_CONCERNS" and not cc.has_concern_reference(comment):
            errors.append(f"DONE_WITH_CONCERNS 缺少 concern: 引用: {line}")
        if tid is None:
            errors.append(f"STATUS 行必须带工单号: {line}")
            continue
        if tid not in tickets:
            errors.append(f"STATUS 指向未知工单 {tid}: {line}")
            continue
        if tid in states:
            errors.append(f"工单 {tid} 有多条 STATUS 行")
        states[tid] = state
    if require_all:
        missing = sorted(set(tickets) - set(states))
        if missing:
            errors.append("缺少 STATUS 的工单: " + ", ".join(missing))
    return errors, states


def check_stage(
    manifest_path: str | Path,
    stage: str,
    *,
    repo: str | Path | None = None,
) -> dict:
    """按阶段校验清单生命周期、证据结构与收尾门。"""
    if stage not in STAGES:
        raise GateError(f"未知阶段 {stage!r}；可选: {', '.join(STAGES)}")
    manifest = Path(manifest_path).expanduser().resolve()
    if not manifest.is_file():
        raise GateError(f"清单不存在: {manifest}")
    repo_root = resolve_repo(repo, manifest)
    text = _read_text(manifest)
    cm = _check_manifest_module()

    errors: list[str] = list(cm.check_manifest(text, final=False))
    tickets, ticket_errors = cm.parse_ticket_rows(_section(text, "工单") or "")
    for err in ticket_errors:
        if err not in errors:
            errors.append(err)

    baseline = _extract_baseline_commit(text)
    if not baseline:
        errors.append("清单 `## 基线` 未找到 commit SHA")
    else:
        verify = _git(repo_root, "rev-parse", "--verify", f"{baseline}^{{commit}}", check=False)
        if verify.returncode != 0:
            errors.append(f"清单基线 commit 无法解析: {baseline}")
        else:
            anc = _git(repo_root, "merge-base", "--is-ancestor", baseline, "HEAD", check=False)
            if anc.returncode != 0:
                errors.append(f"清单基线 {baseline} 不是当前 HEAD 的祖先")

    status_errors, states = _validate_statuses(
        text, tickets, require_all=(stage == "closeout")
    )
    errors.extend(status_errors)
    if stage == "closeout":
        for line, state, tid, _comment in _check_complete_module().parse_status_tokens(text):
            if state not in _STATUS_TERMINAL:
                errors.append(f"工单 {tid or '?'} 未进入终态: {state} ({line.strip()})")

    if stage == "closeout":
        validation = _section(text, "验证") or ""
        body = "\n".join(
            line for line in validation.splitlines() if not line.strip().startswith("STATUS:")
        ).strip()
        if not body or "（收尾回填）" in body:
            errors.append("收尾要求 `## 验证` 已回填（不能保留占位符）")

    # 证据：execute/review 检查已标 DONE 的票；closeout 检查全部票。
    check_tickets: list[str]
    if stage == "closeout":
        check_tickets = sorted(tickets)
    elif stage in ("execute", "review"):
        check_tickets = sorted(t for t, state in states.items() if state in _STATUS_TERMINAL)
    else:
        check_tickets = []
    if check_tickets:
        current_fp = worktree_fingerprint(repo_root, _exclude_for_manifest(repo_root, manifest))
        errors.extend(_evidence_errors(manifest, check_tickets, current_fp))

    return {
        "schema": "kickoff-gate-check/v1",
        "ok": not errors,
        "stage": stage,
        "manifest": str(manifest),
        "baseline": baseline,
        "tickets": sorted(tickets),
        "states": states,
        "evidence_checked": check_tickets,
        "errors": errors,
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _print_json(payload: dict) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def _cmd_route(args: argparse.Namespace) -> int:
    try:
        result = route_decision(
            args.repo,
            base=args.base,
            manifest=args.manifest,
            independent_changes=args.independent_changes,
            irreversible=args.irreversible,
            cross_session=args.cross_session,
            extra_contract_globs=tuple(args.contract_glob or ()),
        )
    except GateError as exc:
        print(f"❌ {exc}", file=sys.stderr)
        return 2
    enforce_failed = bool(args.enforce and result["decision"] == "batch" and not result["manifest"])
    result["enforced"] = bool(args.enforce)
    result["enforce_failed"] = enforce_failed
    if args.json:
        _print_json(result)
    else:
        print(f"路由判定：{result['decision']}（基线 {result['base'][:12]}，变更 {len(result['changed_files'])} 个文件）")
        if result["modules"]:
            print("  模块：" + ", ".join(result["modules"]))
        if result["contract_hits"]:
            print("  契约/迁移命中：" + ", ".join(result["contract_hits"]))
        if result["reasons"]:
            print("  批次理由：" + "；".join(result["reasons"]))
        if enforce_failed:
            print("  ❌ batch 路径缺少批次清单；请先按步骤 0 产出 .scratch/<slug>/batch.md", file=sys.stderr)
        elif result["decision"] == "direct":
            print("  未观察到客观批次触发；可独立验收改动数/不可回退等语义判据仍需调用方确认。")
    if enforce_failed:
        return 1
    return 0


def _cmd_check(args: argparse.Namespace) -> int:
    try:
        result = check_stage(args.manifest, args.stage, repo=args.repo)
    except GateError as exc:
        print(f"❌ {exc}", file=sys.stderr)
        return 2
    if args.json:
        _print_json(result)
    else:
        print(f"门禁校验 — {result['manifest']}（阶段 {result['stage']}）")
        if result["ok"]:
            print(f"✅ 通过；证据核对工单: {', '.join(result['evidence_checked']) or '无'}")
        else:
            print(f"❌ 发现 {len(result['errors'])} 个问题：")
            for err in result["errors"]:
                print(f"  - {err}")
    return 0 if result["ok"] else 1


def _cmd_record(args: argparse.Namespace) -> int:
    command = list(getattr(args, "record_command", []) or [])
    if command and command[0] == "--":
        command = command[1:]
    if not command:
        print("❌ record 缺少命令；用法: record <manifest> --ticket T-01 -- <command...>", file=sys.stderr)
        return 2
    try:
        record, target = record_evidence(
            args.manifest,
            args.ticket,
            command,
            repo=args.repo,
            cwd=args.cwd,
            timeout=args.timeout,
            note=args.note,
        )
    except GateError as exc:
        print(f"❌ {exc}", file=sys.stderr)
        return 2
    print(
        f"记录证据：{target}\n"
        f"  ticket={record['ticket']} exit={record['exit_code']} "
        f"duration={record['duration_ms']}ms fingerprint={record['worktree_fingerprint'][:23]}..."
    )
    if record["worktree_fingerprint_before"] != record["worktree_fingerprint"]:
        print("  ⚠️ 命令运行期间工作树发生变化；请在稳定后的工作树重跑后再作为完成证据。")
    return 0 if record["exit_code"] == 0 else 1


# ---------------------------------------------------------------------------
# 自检
# ---------------------------------------------------------------------------


def _self_test() -> int:
    failures: list[str] = []

    def expect(label: str, ok: bool, detail: str = "") -> None:
        print(f"{'✅' if ok else '❌'} {label}" + (f"：{detail}" if detail else ""))
        if not ok:
            failures.append(f"{label} {detail}".strip())

    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "repo"
        repo.mkdir()

        def git_run(*args: str) -> str:
            proc = subprocess.run(
                ["git", "-C", str(repo), *args],
                check=True,
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            return proc.stdout.strip()

        git_run("init", "-q")
        git_run("config", "user.email", "selftest@example.com")
        git_run("config", "user.name", "Kickoff Gate Self Test")
        (repo / "src" / "alpha").mkdir(parents=True)
        (repo / "src" / "beta").mkdir(parents=True)
        (repo / "migrations").mkdir()
        (repo / "src" / "alpha" / "a.py").write_text("VALUE = 1\n", encoding="utf-8")
        (repo / "src" / "beta" / "b.py").write_text("OTHER = 1\n", encoding="utf-8")
        (repo / "migrations" / "001.sql").write_text("SELECT 1;\n", encoding="utf-8")
        git_run("add", ".")
        git_run("commit", "-q", "-m", "baseline")
        baseline = git_run("rev-parse", "HEAD")

        # 1. 路由：单模块 → direct
        (repo / "src" / "alpha" / "a.py").write_text("VALUE = 2\n", encoding="utf-8")
        route = route_decision(repo, base=baseline)
        expect("route 单模块 direct", route["decision"] == "direct", str(route["reasons"]))

        # 2. 路由：跨模块 → batch
        (repo / "src" / "beta" / "b.py").write_text("OTHER = 2\n", encoding="utf-8")
        route = route_decision(repo, base=baseline)
        expect("route 跨模块 batch", route["decision"] == "batch", str(route["modules"]))

        # 3. 路由：契约/迁移路径 → batch
        git_run("checkout", "--", "src/alpha/a.py", "src/beta/b.py")
        (repo / "migrations" / "001.sql").write_text("SELECT 2;\n", encoding="utf-8")
        route = route_decision(repo, base=baseline)
        expect("route 迁移文件 batch", route["decision"] == "batch" and bool(route["contract_hits"]))
        git_run("checkout", "--", "migrations/001.sql")

        # 4. 清单生命周期
        batch_dir = repo / ".scratch" / "selftest"
        batch_dir.mkdir(parents=True)
        manifest = batch_dir / "batch.md"
        manifest_text = f"""# 自检批次

## 基线

- 基线 commit：{baseline}，工作树干净

## 工件

- `spec.md`

## 候选→票

- C1 → T-01
- C2 → T-02
- C3 → 拒绝：本轮不做

## 工单

- T-01：运行自检命令并输出 ok
- T-02：运行第二个自检命令并输出 ok

## 验证

（收尾回填）
"""
        manifest.write_text(manifest_text, encoding="utf-8")

        route = route_decision(repo, manifest=manifest)
        expect(
            "route 清单存在 batch 并从清单取基线",
            route["decision"] == "batch" and route["base"] == baseline,
            str(route["reasons"]),
        )

        result = check_stage(manifest, "plan")
        expect("check plan 通过", result["ok"], str(result["errors"]))

        # 5. DONE 缺证据 → execute 失败
        manifest.write_text(manifest_text + "\nSTATUS: DONE T-01\n", encoding="utf-8")
        result = check_stage(manifest, "execute")
        expect("execute DONE 缺证据失败", not result["ok"] and any("证据" in e for e in result["errors"]))

        # 6. 记录成功证据 → execute 通过
        rec, _ = record_evidence(
            manifest, "T-01", [sys.executable, "-c", "print('ok')"]
        )
        expect("record 成功命令 exit=0", rec["exit_code"] == 0)
        result = check_stage(manifest, "execute")
        expect("execute 有新鲜证据通过", result["ok"], str(result["errors"]))

        # 7. 记录失败命令不满足完成证据
        bad_rec, _ = record_evidence(
            manifest, "T-02", [sys.executable, "-c", "import sys; sys.exit(1)"]
        )
        expect("record 失败命令 exit=1", bad_rec["exit_code"] == 1)
        manifest.write_text(
            manifest_text + "\nSTATUS: DONE T-01\nSTATUS: DONE T-02\n", encoding="utf-8"
        )
        result = check_stage(manifest, "execute")
        expect(
            "execute 失败证据不算通过",
            not result["ok"] and any("T-02" in e and "证据" in e for e in result["errors"]),
        )

        # 8. T-02 成功证据 + 回填验证 → closeout 通过
        record_evidence(manifest, "T-02", [sys.executable, "-c", "print('ok')"])
        final_text = manifest_text.replace(
            "（收尾回填）",
            "复核：自审；命令 python -c print('ok') 退出 0；未验证项：无",
        ) + "\nSTATUS: DONE T-01\nSTATUS: DONE T-02\n"
        manifest.write_text(final_text, encoding="utf-8")
        result = check_stage(manifest, "closeout")
        expect("closeout 通过", result["ok"], str(result["errors"]))

        # 9. 占位符不能蒙混过关
        placeholder_text = manifest_text + "\nSTATUS: DONE T-01\nSTATUS: DONE T-02\n"
        manifest.write_text(placeholder_text, encoding="utf-8")
        result = check_stage(manifest, "closeout")
        expect(
            "closeout 拒绝占位符验证段",
            not result["ok"] and any("占位符" in e for e in result["errors"]),
        )

        # 10. 工作树变化后证据过期
        manifest.write_text(final_text, encoding="utf-8")
        (repo / "src" / "alpha" / "a.py").write_text("VALUE = 3\n", encoding="utf-8")
        result = check_stage(manifest, "closeout")
        expect(
            "closeout 拒绝过期证据",
            not result["ok"] and any("过期" in e for e in result["errors"]),
        )

        # 11. DONE_WITH_CONCERNS 缺 concern 引用
        (repo / "src" / "alpha" / "a.py").write_text("VALUE = 1\n", encoding="utf-8")
        concerning = final_text.replace("STATUS: DONE T-01", "STATUS: DONE_WITH_CONCERNS T-01")
        manifest.write_text(concerning, encoding="utf-8")
        result = check_stage(manifest, "closeout")
        expect(
            "closeout 拒绝无 concern 指针",
            not result["ok"] and any("concern" in e for e in result["errors"]),
        )

        # 12. 未知工单 STATUS
        manifest.write_text(final_text + "STATUS: DONE T-99\n", encoding="utf-8")
        result = check_stage(manifest, "execute")
        expect(
            "execute 拒绝未知工单 STATUS",
            not result["ok"] and any("T-99" in e for e in result["errors"]),
        )

    print()
    if failures:
        print(f"❌ 自检失败 {len(failures)} 项：")
        for item in failures:
            print(f"  - {item}")
        return 1
    print("✅ 自检全部通过")
    return 0


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kickoff-gate.py",
        description="project-kickoff 运行时门禁：路由、清单生命周期、证据结构、收尾门。",
    )
    parser.add_argument("--self-test", action="store_true", help="运行内置正反例自检")
    sub = parser.add_subparsers(dest="command")

    p_route = sub.add_parser("route", help="按 git/文件事实判定 direct / batch")
    p_route.add_argument("--repo", help="目标仓库路径（默认当前目录）")
    p_route.add_argument("--base", help="比较基线（默认 manifest 基线、KICKOFF_BASE 或 HEAD）")
    p_route.add_argument("--manifest", help="批次清单路径；存在即按 batch 处理")
    p_route.add_argument("--independent-changes", type=int, default=1,
                         help="可独立验收的改动数量（语义事实，调用方给出）")
    p_route.add_argument("--irreversible", action="store_true", help="失败不可局部回退")
    p_route.add_argument("--cross-session", action="store_true", help="需要跨会话/跨人恢复")
    p_route.add_argument("--contract-glob", action="append", default=[],
                         help="追加契约路径 glob（可重复）")
    p_route.add_argument("--enforce", action="store_true",
                         help="batch 且无清单时返回非零退出码（供钩子/CI）")
    p_route.add_argument("--json", action="store_true", help="输出 JSON")

    p_check = sub.add_parser("check", help="按阶段校验清单生命周期与证据")
    p_check.add_argument("manifest", help="批次清单 batch.md")
    p_check.add_argument("--stage", required=True, choices=STAGES)
    p_check.add_argument("--repo", help="目标仓库路径（默认从清单位置推断）")
    p_check.add_argument("--json", action="store_true", help="输出 JSON")

    p_record = sub.add_parser("record", help="运行验证命令并追加证据收据")
    p_record.add_argument("manifest", help="批次清单 batch.md")
    p_record.add_argument("--ticket", required=True, help="工单号，如 T-01")
    p_record.add_argument("--repo", help="目标仓库路径（默认从清单位置推断）")
    p_record.add_argument("--cwd", help="命令运行目录（默认仓库根）")
    p_record.add_argument("--timeout", type=float, help="命令超时秒数")
    p_record.add_argument("--note", help="给这条证据的备注")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    args, unknown = parser.parse_known_args(raw_argv)
    if args.self_test:
        return _self_test()
    if not args.command:
        parser.print_help()
        return 2
    if args.command == "route":
        if unknown:
            parser.error("未知参数: " + " ".join(unknown))
        return _cmd_route(args)
    if args.command == "check":
        if unknown:
            parser.error("未知参数: " + " ".join(unknown))
        return _cmd_check(args)
    if args.command == "record":
        if "--" not in raw_argv:
            parser.error("record 必须用 -- 分隔要运行的命令")
        args.record_command = unknown
        return _cmd_record(args)
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
