#!/usr/bin/env python3
"""check-manifest.py — 批次清单（batch.md）结构与闭合校验。

为什么存在（2026-12-31 事故）：`check-complete.py` 只校验 STATUS token，而编排文件在
「串行/单人」路径上是**可选**的 ⇒ 不建清单就没有完成门，整批可以无票、无工件、无复核
地一路「全绿」。本脚本把步骤 0 的强制产出变成机械事实：清单必须存在、候选→票必须闭合、
拒绝必须有理由；收尾模式还要求每张票进入终态。

用法：
  python scripts/check-manifest.py <batch.md>            # 开工/实施中：结构 + 闭合
  python scripts/check-manifest.py <batch.md> --final    # 收尾：另要求 STATUS 全部终态、验证段已回填

清单必备节（二级标题，缺任一即失败）：
  ## 基线        基线 commit 与开工时工作树状态
  ## 工件        审查/方案工件路径（非空）
  ## 候选→票     每条候选一行：`- <候选id> → <票号>` 或 `- <候选id> → 拒绝：<理由>`
  ## 工单        每张票一行：`- <票号>：<可执行验收>`
  ## 验证        收尾回填：复核结论、命令与结果、未验证项

退出码：0 = 通过；1 = 结构/闭合/终态违规；2 = 文件缺失或参数错误。
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import sys
from pathlib import Path

__all__ = [
    "REQUIRED_SECTIONS",
    "check_manifest",
    "parse_candidate_rows",
    "parse_ticket_rows",
]

REQUIRED_SECTIONS = ("基线", "工件", "候选→票", "工单", "验证")

_TICKET_RE = re.compile(r"T-\d+[A-Za-z0-9-]*")
_CANDIDATE_ROW_RE = re.compile(r"^-\s*(?P<cid>[^\s→]+)\s*→\s*(?P<disp>.+?)\s*$")
_TICKET_ROW_RE = re.compile(r"^-\s*(?P<tid>T-\d+[A-Za-z0-9-]*)\s*[：:]\s*(?P<acc>.+?)\s*$")
_REJECT_PREFIX = "拒绝："


def _section(text: str, title: str) -> str | None:
    """取 `## <title>` 节正文（到下一个二级标题）。"""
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


def _without_status_lines(section: str) -> str:
    """去掉 STATUS 行后的正文（终态 token 常与验证段同处文件末尾，不应冒充「已回填」）。"""
    lines = [
        line for line in section.splitlines() if not line.strip().startswith("STATUS:")
    ]
    return "\n".join(lines).strip()


_PLACEHOLDER = "（收尾回填）"


def _validation_filled(section: str) -> bool:
    """验证段是否真的回填（占位符不算）。"""
    body = _without_status_lines(section)
    return bool(body) and _PLACEHOLDER not in body


def parse_candidate_rows(section: str) -> tuple[list[tuple[str, str]], list[str]]:
    """解析候选→票行；返回 ([(候选id, 处置文本)], 结构错误)。"""
    rows: list[tuple[str, str]] = []
    errors: list[str] = []
    seen: set[str] = set()
    for raw in section.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if not line.startswith("-"):
            errors.append(f"候选→票 段出现非列表行：{line!r}")
            continue
        match = _CANDIDATE_ROW_RE.match(line)
        if not match:
            errors.append(f"候选行缺少「→ 票号」或「→ {_REJECT_PREFIX}理由」：{line!r}")
            continue
        cid, disp = match.group("cid"), match.group("disp").strip()
        if cid in seen:
            errors.append(f"候选 {cid} 重复登记")
        seen.add(cid)
        if disp.startswith(_REJECT_PREFIX):
            reason = disp[len(_REJECT_PREFIX):].strip()
            if not reason:
                errors.append(f"候选 {cid} 的拒绝理由为空")
        elif not _TICKET_RE.fullmatch(disp):
            errors.append(f"候选 {cid} 的处置既不是票号也不是「{_REJECT_PREFIX}理由」：{disp!r}")
        rows.append((cid, disp))
    return rows, errors


def parse_ticket_rows(section: str) -> tuple[dict[str, str], list[str]]:
    """解析工单行；返回 ({票号: 验收}, 结构错误)。"""
    tickets: dict[str, str] = {}
    errors: list[str] = []
    for raw in section.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        match = _TICKET_ROW_RE.match(line)
        if not match:
            errors.append(f"工单行格式应为 `- T-…：<验收>`：{line!r}")
            continue
        tid, acc = match.group("tid"), match.group("acc").strip()
        if tid in tickets:
            errors.append(f"工单 {tid} 重复登记")
        if not acc:
            errors.append(f"工单 {tid} 缺少可执行验收")
        tickets[tid] = acc
    return tickets, errors


def _load_check_complete():
    """加载同目录的 check-complete.py（文件名带连字符，不能直接 import）。"""
    path = Path(__file__).resolve().with_name("check-complete.py")
    spec = importlib.util.spec_from_file_location("kickoff_check_complete", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"无法加载 {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_manifest(text: str, *, final: bool = False) -> list[str]:
    """校验清单；返回违规清单（空 = 通过）。"""
    errors: list[str] = []

    sections: dict[str, str] = {}
    for name in REQUIRED_SECTIONS:
        body = _section(text, name)
        if body is None:
            errors.append(f"缺少必备节「## {name}」")
        else:
            sections[name] = body

    if "基线" in sections and not sections["基线"].strip():
        errors.append("「## 基线」为空：写基线 commit 与开工时工作树状态")
    if "工件" in sections and not sections["工件"].strip():
        errors.append("「## 工件」为空：写审查/方案工件路径")

    candidate_rows: list[tuple[str, str]] = []
    if "候选→票" in sections:
        candidate_rows, row_errors = parse_candidate_rows(sections["候选→票"])
        errors.extend(row_errors)
        if not candidate_rows:
            errors.append("「## 候选→票」没有候选行：候选数必须是已知事实")

    tickets: dict[str, str] = {}
    if "工单" in sections:
        tickets, ticket_errors = parse_ticket_rows(sections["工单"])
        errors.extend(ticket_errors)

    referenced = {disp for _, disp in candidate_rows if _TICKET_RE.fullmatch(disp)}
    for tid in sorted(referenced - set(tickets)):
        errors.append(f"候选映射引用了工单 {tid}，但「## 工单」里没有它")
    for tid in sorted(set(tickets) - referenced):
        errors.append(f"工单 {tid} 没有对应候选（候选→票不闭合）")

    if final:
        if "验证" in sections and not _validation_filled(sections["验证"]):
            errors.append("收尾模式要求「## 验证」已回填（复核结论/命令与结果/未验证项）")
        try:
            cp = _load_check_complete()
        except Exception as exc:  # pragma: no cover - 环境缺文件时明确报错
            errors.append(f"无法加载 check-complete.py：{exc}")
        else:
            tokens = cp.parse_status_tokens(text)
            expected = sorted(tickets)
            errors.extend(cp.validate_ticket_set(tokens, expected))
            for line, state, tid, comment in tokens:
                if tid is None:
                    errors.append(f"收尾模式的 STATUS 行必须带票号：{line!r}")
                elif state not in cp.TERMINAL_STATES:
                    errors.append(f"工单 {tid} 未进入终态：{state}")
                elif state == "DONE_WITH_CONCERNS" and not cp.has_concern_reference(comment):
                    errors.append(f"工单 {tid} 为 DONE_WITH_CONCERNS 但缺 concern: 引用")

    return errors


def _self_test() -> int:
    """正反例自检（不依赖仓库状态）。"""
    good = """# 批次示例

## 基线

- 基线 commit：abc123，工作树干净

## 工件

- `research/example.md`

## 候选→票

- C1 → T-9001
- C2 → T-9002
- C3 → 拒绝：需要独立预注册，本轮不做

## 工单

- T-9001：单测覆盖 C1 的边界
- T-9002：对照矩阵 N 格全过

## 验证

（收尾回填）
"""
    final_good = good.replace(
        "（收尾回填）",
        "独立复核 0C/0I；`gate --full` 15/15；未跑 e2e（无 GPU）",
    ) + "\nSTATUS: DONE T-9001\nSTATUS: DONE T-9002\n"

    cases = [
        ("完整清单", good, False, True),
        ("收尾完整", final_good, True, True),
        ("缺验证节", lambda t: t.replace("## 验证\n\n（收尾回填）\n", ""), False, False),
        ("拒绝无理由", lambda t: t.replace("拒绝：需要独立预注册，本轮不做", "拒绝："), False, False),
        ("候选无处置", lambda t: t.replace("C3 → 拒绝：需要独立预注册，本轮不做", "C3"), False, False),
        ("工单缺验收", lambda t: t.replace("- T-9002：对照矩阵 N 格全过", "- T-9002："), False, False),
        ("候选与工单不闭合", lambda t: t.replace("- T-9002：对照矩阵 N 格全过\n", ""), False, False),
        ("收尾有非终态", lambda t: final_good.replace("STATUS: DONE T-9002", "STATUS: BLOCKED T-9002"), True, False),
        ("收尾缺验证回填", lambda t: final_good.replace("独立复核 0C/0I；`gate --full` 15/15；未跑 e2e（无 GPU）", ""), True, False),
        ("收尾验证仍为占位符", lambda t: final_good.replace("独立复核 0C/0I；`gate --full` 15/15；未跑 e2e（无 GPU）", "（收尾回填）"), True, False),
    ]
    failed = 0
    for label, text, final, want_ok in cases:
        errors = check_manifest(text if isinstance(text, str) else text(good), final=final)
        got_ok = not errors
        status = "OK" if got_ok == want_ok else "FAIL"
        if got_ok != want_ok:
            failed += 1
        print(f"[self-test] {status} {label}：{'通过' if got_ok else errors[0]}")
    print(f"[self-test] {'全部通过' if not failed else f'{failed} 项失败'}")
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", nargs="?", help="批次清单路径")
    parser.add_argument("--final", action="store_true", help="收尾模式：终态与验证回填")
    parser.add_argument("--self-test", action="store_true", help="正反例自检")
    args = parser.parse_args(argv)

    if args.self_test:
        return _self_test()
    if not args.manifest:
        parser.error("需要清单路径或 --self-test")

    path = Path(args.manifest)
    if not path.is_file():
        print(f"[manifest] 文件不存在：{path}", file=sys.stderr)
        return 2
    errors = check_manifest(path.read_text(encoding="utf-8"), final=args.final)
    if errors:
        print(f"[manifest] {path} 不通过（{len(errors)} 项）：", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(f"[manifest] OK：{path}{'（收尾）' if args.final else ''}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
