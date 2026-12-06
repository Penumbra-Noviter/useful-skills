#!/usr/bin/env python3
"""check-complete.py — 完成门校验脚本（P0-3 硬化版，2026-09-20 落地）

project-kickoff 编排文件（orchestration.md）的 STATUS token 完成度校验。
在波末合并前与期末门禁点调用，确保所有工单已进入终态才允许前进。

用法：
  python scripts/check-complete.py <orchestration.md 路径> [--tickets T-01,T-02,...]

STATUS 行格式（P0-3 硬化，向后兼容旧格式）：
  STATUS: DONE                                          # 旧格式（无工单号）
  STATUS: DONE T-01                                     # 带工单号
  STATUS: DONE_WITH_CONCERNS T-01 # concern: <位置>     # 带 concern 引用

校验规则：
  1. --tickets 提供预期工单清单时：每个预期工单恰有一个状态
     （缺失 / 重复 / 未知工单号 → 不通过）；该模式下每条 STATUS 行必须带工单号。
  2. DONE_WITH_CONCERNS 必须带 `concern:` 引用（指向 progress 段或证据文件位置）；
     未带引用 = 顾虑未落盘 = 按 BLOCKED 处置（与 kickoff 契约「未落盘 = 验收标准
     未满足」一致）。
  3. 连续 BLOCKED ≥ 3 → 提示升级人工裁决。

退出码：
  0 — 全部工单已完成且校验通过
  1 — 存在未完成工单 / 校验失败（缺票、重复、未知工单号、concern 未落盘、未知状态）
  2 — 文件不存在、未找到 STATUS token 或参数格式错误
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# 可接受终态
TERMINAL_STATES = frozenset({"DONE", "DONE_WITH_CONCERNS"})
# 非终态
NON_TERMINAL_STATES = frozenset({"NEEDS_CONTEXT", "BLOCKED"})
# 所有合法状态
ALL_STATES = TERMINAL_STATES | NON_TERMINAL_STATES

# 连续阻断上限
MAX_BLOCKED_CONSECUTIVE = 3

# DONE_WITH_CONCERNS 必须携带的顾虑落盘引用标签
CONCERN_TAG = "concern:"


def parse_status_tokens(text: str) -> list[tuple[str, str, str | None, str]]:
    """从编排文件提取所有 STATUS token，返回 [(行原文, 状态值, 工单号, 注释), ...]。

    格式：`STATUS: <状态> [<工单号>] [# 注释]`，大小写敏感，冒号后空格可选；
    工单号与注释为可选项（向后兼容 `STATUS: DONE` / `STATUS: DONE # 备注`）。
    """
    tokens: list[tuple[str, str, str | None, str]] = []
    # 容忍行尾注释（如 `STATUS: DONE T-01 # concern: progress 段`），
    # 避免带注行被静默漏计；工单号必须是一个独立的非注释 token。
    pat = re.compile(r'^STATUS:\s*(\S+)(?:\s+(\S+))?(?:\s*#\s*(.*))?$', re.MULTILINE)
    for m in pat.finditer(text):
        comment = (m.group(3) or "").strip()
        tokens.append((m.group(0), m.group(1), m.group(2), comment))
    return tokens


def has_concern_reference(comment: str) -> bool:
    """DONE_WITH_CONCERNS 是否带 concern 引用（容忍大小写与前后空白）。"""
    return CONCERN_TAG in comment.lower()


def validate_ticket_set(
    tokens: list[tuple[str, str, str | None, str]],
    expected_ids: list[str],
) -> list[str]:
    """--tickets 模式：预期工单清单 vs 实际状态行校验。

    Returns:
        errors: 缺票 / 重复 / 未知工单号 / 缺工单号 的清单。
    """
    errors: list[str] = []
    counts: dict[str, int] = {}
    no_id_lines: list[str] = []

    for line, _state, tid, _comment in tokens:
        if tid is None:
            no_id_lines.append(line.strip())
            continue
        counts[tid] = counts.get(tid, 0) + 1

    if no_id_lines:
        errors.append(
            "--tickets 模式下所有 STATUS 行必须带工单号；以下行缺工单号: "
            + "；".join(no_id_lines)
        )

    for tid in sorted(set(counts) - set(expected_ids)):
        errors.append(f"未知工单号（不在 --tickets 清单中）: {tid}")
    for tid in sorted(set(expected_ids) - set(counts)):
        errors.append(f"缺票（预期工单无状态）: {tid}")
    for tid in sorted(t for t, c in counts.items() if c > 1):
        errors.append(f"重复状态（同一工单多条 STATUS）: {tid}")

    return errors


def parse_args(argv: list[str]) -> tuple[Path | None, list[str] | None, str | None]:
    """解析参数，返回 (编排文件路径, 预期工单列表或 None, 错误信息或 None)。"""
    if len(argv) < 2:
        return None, None, "用法: python scripts/check-complete.py <orchestration.md 路径> [--tickets 工单号列表]"

    path = Path(argv[1])
    tickets: list[str] | None = None
    i = 2
    while i < len(argv):
        if argv[i] == "--tickets":
            if i + 1 >= len(argv):
                return path, None, "--tickets 缺少工单号列表参数"
            tickets = [t.strip() for t in argv[i + 1].split(",") if t.strip()]
            if not tickets:
                return path, None, "--tickets 工单号列表为空"
            i += 2
        else:
            return path, None, f"未知参数: {argv[i]}"

    return path, tickets, None


def main() -> int:
    path, expected_ids, arg_err = parse_args(sys.argv)
    if arg_err:
        print(f"❌ {arg_err}", file=sys.stderr)
        return 2
    if path is None:
        return 2

    if not path.is_file():
        print(f"❌ 文件不存在: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8")
    tokens = parse_status_tokens(text)

    if not tokens:
        print("⚠️  未找到 STATUS token（编排文件格式不正确或为空）")
        return 2

    errors: list[str] = []
    non_terminal_lines: list[str] = []

    # 状态合法性分组：已知状态 + 终态校验（CONCERNS 缺引用 = 非终态）
    for line, state, _tid, comment in tokens:
        if state not in ALL_STATES:
            errors.append(f"未知状态: {line.strip()}")
        elif state == "DONE_WITH_CONCERNS" and not has_concern_reference(comment):
            non_terminal_lines.append(
                f"{line.strip()} ← DONE_WITH_CONCERNS 未带 concern: 引用，顾虑未落盘，按 BLOCKED 处置"
            )
        elif state in NON_TERMINAL_STATES:
            non_terminal_lines.append(line.strip())

    # 报告
    total = len(tokens)
    terminal = sum(
        1 for _, s, _, c in tokens
        if s in TERMINAL_STATES and (s != "DONE_WITH_CONCERNS" or has_concern_reference(c))
    )
    concerns_ok = sum(
        1 for _, s, _, c in tokens
        if s == "DONE_WITH_CONCERNS" and has_concern_reference(c)
    )
    concerns_bad = sum(
        1 for _, s, _, c in tokens
        if s == "DONE_WITH_CONCERNS" and not has_concern_reference(c)
    )
    non_terminal = len(non_terminal_lines)
    unknown = sum(1 for _, s, _, _ in tokens if s not in ALL_STATES)

    print(f"📋 完成门校验 — {path.name}")
    print(f"   工单总数: {total}")
    print(f"   ✅ 已完成 (DONE / DONE_WITH_CONCERNS): {terminal}")
    if concerns_ok:
        print(f"   ⚠️  DONE_WITH_CONCERNS（带 concern 引用）: {concerns_ok}")
    if concerns_bad:
        print(f"   ❌ DONE_WITH_CONCERNS 未带 concern 引用（按 BLOCKED 处置）: {concerns_bad}")
    if non_terminal:
        print(f"   ⏳ 未完成/未落盘 (NEEDS_CONTEXT/BLOCKED/CONCERNS 缺引用): {non_terminal}")
    if unknown:
        print(f"   ❓ 未知状态: {unknown}")

    # 工单清单校验（--tickets 模式）
    if expected_ids is not None:
        errors.extend(validate_ticket_set(tokens, expected_ids))

    # 逐条列出非终态
    if non_terminal_lines:
        print()
        print("   未完成工单:")
        for line in non_terminal_lines:
            print(f"     - {line}")

    # 连续阻断上限检查
    blocked_consecutive = 0
    for _line, state, _tid, _comment in tokens:
        if state == "BLOCKED":
            blocked_consecutive += 1
            if blocked_consecutive >= MAX_BLOCKED_CONSECUTIVE:
                print()
                print(f"   ⚠️  连续 BLOCKED ≥ {MAX_BLOCKED_CONSECUTIVE} 次，建议升级人工裁决")
                break
        else:
            blocked_consecutive = 0

    # 退出码
    if not errors and non_terminal == 0 and unknown == 0:
        print()
        print("✅ 通过 — 全部工单已完成且校验通过")
        return 0

    print()
    if errors:
        print("❌ 未通过 — 校验错误:")
        for e in errors:
            print(f"  - {e}")
    elif non_terminal > 0:
        print(f"❌ 未通过 — {non_terminal} 张工单未完成")
    else:
        print(f"❌ 未通过 — {unknown} 张工单状态未知")
    return 1


if __name__ == "__main__":
    sys.exit(main())