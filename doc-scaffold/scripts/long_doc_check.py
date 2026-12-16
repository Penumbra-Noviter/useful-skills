#!/usr/bin/env python
"""long_doc_check.py —— 超长文档索引化/分卷阈值诊断（doc-scaffold 内置，不随项目分发）。

用途：`doc-scaffold` 步骤 3.5 判定目标项目的核心文档是否超过「索引化 / 分卷」阈值。
它是**诊断脚本**，不是 pre-commit 门禁：不同项目的文档规模不同，硬挂到所有项目会误伤。

默认阈值（可用参数覆盖）：

- 日志型（`DEV_LOG.md` / `CHANGELOG.md`）：> 500 行 或 > 60 KB（任一命中）⇒ 需索引化。
- 参考型（`PROJECT_REFERENCE.md` / `CODE_WIKI.md` / `DOCUMENTATION_STANDARDS.md`）：
  > 2000 行 或 > 100 KB（任一命中）⇒ 分卷候选。

用法::

    python scripts/long_doc_check.py --root D:\\path\\to\\project
    python scripts/long_doc_check.py --root . --json

退出码：`0` 全部在阈值内；`1` 有文档超阈值（需按 references/long-doc-rolling.md 处理）；
`2` 根目录不存在或参数错误。
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

__all__ = [
    "LOG_DOCS", "REF_DOCS", "LIMITS", "LongDocVerdict", "check_doc", "main",
]

LOG_DOCS = ("DEV_LOG.md", "CHANGELOG.md")
REF_DOCS = ("PROJECT_REFERENCE.md", "CODE_WIKI.md", "DOCUMENTATION_STANDARDS.md")
LIMITS = {
    "log": {"lines": 500, "bytes": 60 * 1024},
    "ref": {"lines": 2000, "bytes": 100 * 1024},
}


@dataclass(frozen=True)
class LongDocVerdict:
    """单个文档的阈值判定结果。"""

    path: str
    kind: str
    lines: int
    bytes: int
    lines_limit: int
    bytes_limit: int
    over: bool
    reasons: tuple[str, ...]


def check_doc(path: Path, kind: str, limits: dict[str, int]) -> LongDocVerdict:
    """按给定阈值判定单个文档；不存在的文档由调用方过滤。"""
    text = path.read_text(encoding="utf-8")
    lines = len(text.splitlines())
    size = path.stat().st_size
    reasons: list[str] = []
    if lines > limits["lines"]:
        reasons.append(f"行数 {lines} > {limits['lines']}")
    if size > limits["bytes"]:
        reasons.append(f"字节 {size} > {limits['bytes']}")
    return LongDocVerdict(
        path=path.name,
        kind=kind,
        lines=lines,
        bytes=size,
        lines_limit=limits["lines"],
        bytes_limit=limits["bytes"],
        over=bool(reasons),
        reasons=tuple(reasons),
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=".", help="目标项目根目录（默认当前目录）")
    parser.add_argument("--log-lines", type=int, default=LIMITS["log"]["lines"])
    parser.add_argument("--log-kb", type=int, default=LIMITS["log"]["bytes"] // 1024)
    parser.add_argument("--ref-lines", type=int, default=LIMITS["ref"]["lines"])
    parser.add_argument("--ref-kb", type=int, default=LIMITS["ref"]["bytes"] // 1024)
    parser.add_argument("--json", action="store_true", help="输出 JSON（供其他工具消费）")
    args = parser.parse_args(argv)

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        print(f"[long-doc] 目标目录不存在：{root}", file=sys.stderr)
        return 2

    limits = {
        "log": {"lines": args.log_lines, "bytes": args.log_kb * 1024},
        "ref": {"lines": args.ref_lines, "bytes": args.ref_kb * 1024},
    }
    verdicts: list[LongDocVerdict] = []
    for name in LOG_DOCS:
        p = root / name
        if p.is_file():
            verdicts.append(check_doc(p, "log", limits["log"]))
    for name in REF_DOCS:
        p = root / name
        if p.is_file():
            verdicts.append(check_doc(p, "ref", limits["ref"]))

    if not verdicts:
        print(f"[long-doc] 未找到可检查的文档（{', '.join(LOG_DOCS + REF_DOCS)}）：{root}")
        return 0

    over = [v for v in verdicts if v.over]
    if args.json:
        print(json.dumps(
            {
                "root": str(root),
                "limits": limits,
                "verdicts": [asdict(v) for v in verdicts],
                "over": [v.path for v in over],
            },
            ensure_ascii=False,
            indent=2,
        ))
        return 1 if over else 0

    print(f"[long-doc] root={root}")
    width = max(len(v.path) for v in verdicts)
    for v in verdicts:
        verdict = "OVER" if v.over else "ok"
        print(
            f"  {v.path:<{width}}  {v.kind:<3}  {v.lines:>6} 行 / {v.bytes:>8} B"
            f"  (limits {v.lines_limit} 行 / {v.bytes_limit} B)  {verdict}"
        )
        for reason in v.reasons:
            print(f"      - {reason}")
    if over:
        print("\n[long-doc] 超阈值：日志型按 references/long-doc-rolling.md 做索引化；"
              "参考型按项目 DOCUMENTATION_STANDARDS §2.1 做分卷候选。")
        return 1
    print("\n[long-doc] 全部在阈值内：不触发索引化/分卷。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
