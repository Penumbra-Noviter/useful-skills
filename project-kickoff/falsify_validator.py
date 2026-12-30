#!/usr/bin/env python3
"""falsify_validator.py — 证明 validate_skills.py 违规时会变红（门禁敏感度诊断）。

全绿只说明当前无违规，不说明违规时会红。本脚本在临时副本上制造 6 类违约，逐一确认脚本
退出码 1 且报出预期错误；任一类未被抓到 = 门禁失明（盲门禁比没门禁更危险）。

1. 常数定义丢失——把 research 预算上限 从定义段落里删掉（索引行仍在）
2. 常数数值丢失——把并行上限定义的数值删掉（名称仍在）
3. 跨文件引用指向不存在节——`references/plan-tickets.md` §2.1 → §9.9
4. 本文件内引用指向不存在节——（见步骤 2.1）→（见步骤 9.9）
5. 新常数未登记定义处——往「内常数（…）」列表塞一个定位表里没有的名字
6. 工序硬规则结构缺失——删掉 SKILL.md 的「硬规则（阻断式）」标题

用法：python falsify_validator.py   （退出码 0 = 六类违约全部被抓到）
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SRC = Path(__file__).resolve().parent
VALIDATOR = "validate_skills.py"


def run(root: Path) -> tuple[int, str]:
    """在给定根目录跑校验器（经 PROJECT_KICKOFF_SKILL_DIR 覆盖根路径）。"""
    env = dict(os.environ, PROJECT_KICKOFF_SKILL_DIR=str(root))
    proc = subprocess.run(
        [sys.executable, str(root / VALIDATOR)],
        capture_output=True, text=True, encoding="utf-8", env=env,
    )
    return proc.returncode, proc.stdout + proc.stderr


def mutate(path: Path, old: str, new: str) -> None:
    """精确替换一次；fixture 失效（原文找不到）时立即失败，避免假绿。"""
    text = path.read_text(encoding="utf-8")
    if old not in text:
        raise SystemExit(f"fixture 失效：{path.name} 中找不到 {old!r}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


CASES: tuple[tuple[str, str, str, str, str], ...] = (
    (
        "常数定义丢失", "references/plan-tickets.md",
        "（research 预算上限 = 5 来源 / 2000 字）", "（研究预算 = 5 来源 / 2000 字）",
        "定义已丢失",
    ),
    (
        "常数数值丢失", "references/wave-execution.md",
        "单波并行上限默认 3（用户可调整）", "单波并行上限默认若干（用户可调整）",
        "段落内无数字",
    ),
    (
        "跨文件引用指向不存在节", "references/preflight.md",
        "§2.1", "§9.9", "9.9",
    ),
    (
        "本文件内引用指向不存在节", "references/plan-tickets.md",
        "（见步骤 2.1）", "（见步骤 9.9）", "9.9",
    ),
    (
        "新常数未登记定义处", "SKILL.md",
        "内常数（", "内常数（新增测试常数/",
        "定位表里没有定义处",
    ),
    (
        "硬规则结构缺失", "SKILL.md",
        "## 硬规则（阻断式，先读）", "## 规则",
        "硬规则结构缺失",
    ),
)


def main() -> int:
    failures: list[str] = []

    for label, rel, old, new, expect in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "pk"
            shutil.copytree(SRC, root, ignore=shutil.ignore_patterns("__pycache__", ".serena"))
            mutate(root / rel, old, new)
            code, out = run(root)
            ok = code == 1 and expect.replace(" ", "") in out.replace(" ", "")
            print(f"{'✅' if ok else '❌'} {label}: exit={code} 期望包含 {expect!r}")
            if not ok:
                failures.append(f"--- {label} ---\n{out}")

    if failures:
        print("\n❌ falsify 未全部变红：")
        for f in failures:
            print(f)
        return 1

    print(f"\n✅ {len(CASES)} 类违约全部被抓到（门禁有牙齿）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
