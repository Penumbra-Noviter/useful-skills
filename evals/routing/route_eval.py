"""Offline coverage, blind job preparation and scoring. Does not launch a model."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import random
import re
import secrets
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

__all__ = []

_HOME = Path(__file__).resolve().parent
_ROOT = _HOME.parents[1]
_CASES = _HOME / "cases.tsv"
_SUPPORT = {"nature-shared"}
_EXTERNAL = {"universal-exam-cram-coach", "reverse-engineer-anything"}
_KINDS = ("auto", "mixed", "named", "none", "probe")


def _catalog(profile: str, root: Path = _ROOT) -> dict[str, Path]:
    root = Path(root).resolve()
    if profile == "repo":
        files = subprocess.check_output(
            ["git", "ls-files", "*/SKILL.md"], cwd=root, encoding="utf-8"
        ).splitlines()
        paths = [root / name for name in files]
    else:
        paths = [p for pattern in ("*/SKILL.md", "fetchflow/modules/*/SKILL.md",
                                     "universal-exam-cram-coach/skills/*/SKILL.md")
                 for p in root.glob(pattern)]
    catalog = {}
    for path in sorted(paths):
        # Directory IDs are stable even when the frontmatter name differs.
        slug = path.parent.name
        if path.parent.parent == _ROOT / "fetchflow/modules":
            slug = f"fetchflow-{slug}"
        if slug in catalog or not path.is_file():
            raise ValueError(f"重复标识或缺少文件 {path}")
        catalog[slug] = path
    return catalog


def _read_cases(profile: str, catalog: dict[str, Path]) -> dict[str, dict]:
    cases = {}
    covered = set()
    ids = set()
    with _CASES.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if reader.fieldnames != ["id", "kind", "routes", "prompt"]:
            raise ValueError("题库列名不符")
        for row in reader:
            cid, kind = row["id"], row["kind"]
            if (None in row or not all(row.values()) or not re.fullmatch(r"R\d+", cid)
                    or cid in ids or kind not in _KINDS or not row["prompt"].strip()):
                raise ValueError(f"题库第 {reader.line_num} 行无效或重复")
            ids.add(cid)
            paths = [[] if s == "-" else s.split(">") for s in row["routes"].split("|")]
            if kind != "probe" and ((kind == "none") != (paths == [[]])
                                    or (kind != "none" and [] in paths)):
                raise ValueError(f"{cid} 空路径与分组冲突")
            names = {s for path in paths for s in path}
            if profile == "repo" and any(
                s in _EXTERNAL or s.startswith("exam-") or s == "confusion-tracker" for s in names
            ):
                continue
            invalid = (names - catalog.keys()) | (names & _SUPPORT)
            if invalid:
                raise ValueError(f"{cid} 目标缺失或属于支持包 {sorted(invalid)}")
            if kind != "probe":
                covered.update(names)
            cases[cid] = {"kind": kind, "paths": paths, "prompt": row["prompt"]}
    missing = catalog.keys() - _SUPPORT - covered
    if missing:
        raise ValueError(f"以下节点还没有非观察题 {sorted(missing)}")
    return cases


def _prepare(out: Path, cases: dict, runs: int, mode: str, profile: str,
             catalog: dict[str, Path], *, skill_root: Path = _ROOT) -> None:
    if runs < 1 or not cases:
        raise ValueError("需要非空题集和正整数轮次")
    root = Path(skill_root).resolve()
    try:
        revision = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=root, encoding="utf-8",
            stderr=subprocess.DEVNULL,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        revision = None
    jobs = []
    for run in range(1, runs + 1):
        for cid, case in cases.items():
            jobs.append({"job": secrets.token_hex(12), "case": cid, "run": run,
                         "prompt": case["prompt"]})
    random.SystemRandom().shuffle(jobs)
    manifest = {
        "mode": mode, "profile": profile, "runs": runs, "cases": cases,
        "catalog_root": str(root), "revision": revision,
        "files": {s: hashlib.sha256(p.read_bytes()).hexdigest() for s, p in catalog.items()},
        "jobs": [{k: v for k, v in job.items() if k != "prompt"} for job in jobs],
    }
    out.mkdir(parents=True, exist_ok=False)
    (out / "private.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2),
                                     encoding="utf-8")
    with (out / "tasks.jsonl").open("x", encoding="utf-8") as stream:
        for job in jobs:
            public = {"job": job["job"], "prompt": job["prompt"]}
            print(json.dumps(public, ensure_ascii=False), file=stream)
    print(f"{len(jobs)} jobs -> {out}/tasks.jsonl")


def _score(manifest: dict, lines: list[str]) -> dict:
    jobs = {j["job"]: j for j in manifest["jobs"]}
    expected = {(cid, r) for cid in manifest["cases"] for r in range(1, manifest["runs"] + 1)}
    if (len(jobs) != len(expected) or len(jobs) != len(manifest["jobs"])
            or {(j["case"], j["run"]) for j in jobs.values()} != expected):
        raise ValueError("任务清单不完整或重复")
    seen = set()
    counts = defaultdict(Counter)
    paths_seen = defaultdict(set)
    details = []
    for i, line in enumerate(lines, 1):
        row = json.loads(line)
        if not isinstance(row, dict) or not isinstance(row.get("job"), str):
            raise ValueError(f"结果第 {i} 行缺 job")
        key = row["job"]
        if key not in jobs or key in seen:
            raise ValueError(f"结果第 {i} 行任务未知或重复 {key}")
        seen.add(key)
        job = jobs[key]
        cid = job["case"]
        case = manifest["cases"][cid]
        kind, paths = case["kind"], case["paths"]
        actual = row.get("route")
        if not isinstance(actual, list) or not all(isinstance(s, str) and s.strip() for s in actual):
            raise ValueError(f"结果第 {i} 行 route 必须是字符串数组，确定未调用才填 []")
        paths_seen[cid].add(tuple(actual))
        bucket = counts[kind]
        bucket["n"] += 1
        if kind == "none":
            bucket["false_trigger"] += bool(actual)
        elif kind != "probe":
            bucket["first"] += any(actual[:1] == path[:1] for path in paths)
            bucket["target_read"] += any(path[-1] in actual for path in paths)
            bucket["miss_all"] += not actual
            bucket["exact"] += actual in paths
        if kind == "probe" or actual not in paths:
            details.append({**job, "kind": kind, "observed": actual, "reference": paths})
    if missing := jobs.keys() - seen:
        raise ValueError(f"缺失 {len(missing)} 个结果，拒绝出分。示例 {sorted(missing)[:3]}")
    return {"mode": manifest["mode"], "profile": manifest["profile"],
            "runs": manifest["runs"], "counts": dict(counts),
            "varying_cases": sorted(cid for cid, paths in paths_seen.items() if len(paths) > 1),
            "mismatches_and_probes": details}


def _main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    check = subs.add_parser("check")
    prepare = subs.add_parser("prepare")
    for sub in (check, prepare):
        sub.add_argument("--profile", choices=["local", "repo"], default="local")
        sub.add_argument("--skill-root", type=Path, default=None,
                         help="candidate 技能库根目录（默认当前仓库）")
    prepare.add_argument("out", type=Path)
    prepare.add_argument("--runs", type=int, default=3)
    prepare.add_argument("--mode", choices=["plan", "trace"], required=True)
    prepare.add_argument("--ids", nargs="+")
    score = subs.add_parser("score")
    score.add_argument("out", type=Path)
    args = parser.parse_args()
    if args.action == "score":
        manifest = json.loads((args.out / "private.json").read_text(encoding="utf-8"))
        lines = (args.out / "results.jsonl").read_text(encoding="utf-8-sig").splitlines()
        report = _score(manifest, lines)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    skill_root = (args.skill_root or _ROOT).resolve()
    catalog = _catalog(args.profile, skill_root)
    cases = _read_cases(args.profile, catalog)
    if args.action == "check":
        print(f"{args.profile}: {len(catalog)} files, {len(catalog.keys() - _SUPPORT)} "
              f"covered nodes, {len(cases)} cases")
        for kind in _KINDS:
            print(kind, sum(c["kind"] == kind for c in cases.values()))
        return 0
    if args.ids:
        if len(set(args.ids)) != len(args.ids) or set(args.ids) - cases.keys():
            raise ValueError("题号重复或不属于当前 profile")
        cases = {cid: cases[cid] for cid in args.ids}
    _prepare(args.out, cases, args.runs, args.mode, args.profile, catalog,
             skill_root=skill_root)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(_main())
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f"ERROR: {exc}")
