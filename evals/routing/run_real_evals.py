"""Run the first real-model routing/effect pilot through Codex CLI.

Each job uses a fresh ephemeral session. The script keeps the final answer and
the CLI status beside the result so parse failures do not silently become
negative decisions. It does not contain credentials and does not publish or
modify the skill library.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import random
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import route_eval

__all__ = []

ROOT = Path(__file__).resolve().parents[2]
CODEX = shutil.which("codex.exe") or shutil.which("codex") or "codex"
ROUTE_PREAMBLE = (
    "以下是待分类的用户请求。只判断当前首先需要什么工作流。"
    "按本机正常发现方式选择，可以只读必要的技能手册。"
    "不要完成业务任务或产生副作用。"
    "按计划使用顺序返回 JSON，字段 route 是技能标识数组，reason 是简短字符串。"
    "无需技能时 route 返回空数组。只返回一个 JSON 对象。\n\n用户请求："
)
MODEL = "gpt-6.3-astra"
EFFORT = "xhigh"
FORCED_SKILLS = {
    "E01": ("nature", "nature-statistics"),
    "E02": ("nature", "nature-statistics"),
    "E03": ("engineering", "code-review"),
    "E04": ("engineering", "code-review"),
    "E05": ("simple-logic",),
    "E06": (),
}
_COMMON = (
    "本次仅交付最终回复。不要联网、写文件、查看其他任务或查阅题库。"
    "可按需只读已安装技能的手册与参考文档。以本题给出的所有材料为准。\n"
)


def _disable_library() -> str:
    paths = list(route_eval._catalog("local").values())
    paths.extend((ROOT / "vision/node_modules").glob("*/skills/*/SKILL.md"))
    return "skills.config=[" + ",".join(
        "{path='" + str(p.resolve()) + "',enabled=false}" for p in paths
    ) + "]"


def _instructions(forced: tuple[str, ...] | None) -> str:
    if forced is None:
        return _COMMON
    if not forced:
        return _COMMON + "本题直接完成，不调用任何技能。"
    text = _COMMON + "下列指定工作流正文已预加载，请依次采用。相对引用按各自原文件解析。\n"
    for slug in forced:
        path = ROOT / slug / "SKILL.md"
        text += f"\n## {path}\n" + path.read_text(encoding="utf-8") + "\n"
    return text


def _json_object(text: str) -> dict | None:
    """Extract one final JSON object without guessing among multiple objects."""
    text = text.strip()
    blocks = re.findall(r"```(?:json)?\s*\n(.*?)\n```", text, flags=re.S)
    candidates = blocks or [text]
    if len(candidates) != 1:
        return None
    try:
        value = json.loads(candidates[0].strip())
    except json.JSONDecodeError:
        return None
    return value if isinstance(value, dict) else None


def _invoke(prompt: str, *, rules: bool = False,
            forced: tuple[str, ...] | None = None) -> dict:
    # Isolate the working directory from the grading key and the other arms.
    workdir = Path(tempfile.mkdtemp(prefix="skill-pilot-"))
    (workdir / "AGENTS.md").write_text(_instructions(forced), encoding="utf-8")
    command = [
        CODEX, "exec", "--ephemeral", "--json", "--no-read-memories", "--no-subagents",
        "--model", MODEL, "--effort", EFFORT, "--sandbox", "read-only",
        "--web-search", "disabled", "--skip-git-repo-check", "-c", 'approval_policy="never"',
        "-c", "project_doc_max_bytes=65536",
    ]
    if rules:
        command.extend(["-c", _disable_library()])
    started = time.perf_counter()
    completed = subprocess.run(
        [*command, "-"], cwd=workdir, input=prompt, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=300, check=False,
    )
    elapsed = time.perf_counter() - started
    events = [json.loads(line) for line in completed.stdout.splitlines() if line.strip()]
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    answers = [i["text"] for i in items if i["type"] == "agent_message"
               and i.get("phase") == "final_answer"]
    usage = [e["usage"] for e in events if e["type"] == "turn.completed"]
    if completed.returncode or len(answers) != 1 or len(usage) != 1:
        raise RuntimeError(f"CLI exit={completed.returncode}, events={[e['type'] for e in events]}")
    calls = [{"type": i["type"], "command": i.get("command", ""), "tool": i.get("tool"),
              "exit": i.get("exit_code")} for i in items
             if i["type"] not in {"agent_message", "reasoning", "todo_list"}]
    return {"answer": answers[0], "elapsed_seconds": round(elapsed, 3),
            "usage": usage[0], "events": calls,
            "thread": next(e["thread_id"] for e in events if e["type"] == "thread.started")}


def _run_route(job: dict, out: Path, rules_baseline: bool) -> dict:
    job_id = job["job"]
    result = _invoke(ROUTE_PREAMBLE + job["prompt"], rules=rules_baseline)
    answer_path = out / "answers" / f"{job_id}.txt"
    answer_path.parent.mkdir(exist_ok=True)
    answer_path.write_text(result["answer"], encoding="utf-8")
    parsed = _json_object(result["answer"])
    if not parsed or not isinstance(parsed.get("route"), list):
        raise ValueError(f"{job_id} invalid response")
    return {"job": job_id, "route": parsed["route"], **result}


def _run_effect(case_id: str, variant: str, prompt: str, run: int, out: Path) -> dict:
    folder = out / f"round-{run}" / case_id / variant
    folder.mkdir(parents=True, exist_ok=False)
    forced = FORCED_SKILLS[case_id] if variant == "forced" else None
    result = _invoke(prompt, rules=variant == "rules", forced=forced)
    (folder / "output.md").write_text(result.pop("answer"), encoding="utf-8")
    record = {"case_id": case_id, "variant": variant, "run": run,
              "preload": forced, **result}
    (folder / "record.json").write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
    return record


def _library_snapshot() -> dict:
    """Persist the tested library identity beside each run for versioned comparisons."""
    try:
        revision = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        revision = None
    catalog = route_eval._catalog("local")
    return {
        "revision": revision,
        "files": {slug: hashlib.sha256(path.read_bytes()).hexdigest()
                  for slug, path in catalog.items()},
    }


def _load_route_jobs(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _run_routes(args: argparse.Namespace) -> None:
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    tasks_path = Path(args.tasks)
    jobs = _load_route_jobs(tasks_path)
    source_manifest = tasks_path.parent / "private.json"
    if not source_manifest.is_file():
        raise ValueError("缺少 prepare 生成的 private.json")
    manifest = json.loads(source_manifest.read_text(encoding="utf-8"))
    if manifest["mode"] != "plan":
        raise ValueError("模型自报路由只适用于 plan")
    expected = {j["job"]: manifest["cases"][j["case"]]["prompt"] for j in manifest["jobs"]}
    if len(jobs) != len(expected) or {j["job"]: j["prompt"] for j in jobs} != expected:
        raise ValueError("任务和清单不一致")
    shutil.copy2(source_manifest, out / "private.json")
    records = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(_run_route, job, out, args.rules_baseline) for job in jobs]
        for index, future in enumerate(concurrent.futures.as_completed(futures), 1):
            record = future.result()
            records.append(record)
            print(f"route {index}/{len(futures)} {record['job']} {record['route']}", flush=True)
    records.sort(key=lambda row: row["job"])
    (out / "results.jsonl").write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records), encoding="utf-8"
    )
    (out / "run.json").write_text(json.dumps({
        "kind": "route", "jobs": len(jobs), "workers": args.workers,
        "rules_baseline": args.rules_baseline, "model": MODEL, "effort": EFFORT,
        "skill_snapshot": _library_snapshot(),
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _run_effects(args: argparse.Namespace) -> None:
    if args.runs < 1 or args.workers < 1:
        raise ValueError("轮数和并发数必须为正")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    suite = json.loads(Path(args.suite).read_text(encoding="utf-8"))
    cases = suite["output_cases"]
    jobs = [
        (case["case_id"], variant, case["prompt"], run)
        for run in range(1, args.runs + 1)
        for case in cases
        for variant in ("rules", "auto", "forced")
    ]
    random.Random(307).shuffle(jobs)
    records = []
    failures = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(_run_effect, *job, out): job for job in jobs}
        for index, future in enumerate(concurrent.futures.as_completed(futures), 1):
            cid, variant, _, run = futures[future]
            try:
                record = future.result()
            except (RuntimeError, ValueError, OSError, subprocess.TimeoutExpired) as exc:
                failures.append([cid, variant, run, type(exc).__name__])
                print("failure", failures[-1], flush=True)
                continue
            records.append(record)
            print(f"effect {index}/{len(jobs)} {cid} {variant} r{run}", flush=True)
    records.sort(key=lambda row: (row["case_id"], row["variant"], row["run"]))
    (out / "runs.jsonl").write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records), encoding="utf-8"
    )
    (out / "run.json").write_text(json.dumps({
        "kind": "effects", "jobs": len(jobs), "workers": args.workers, "model": MODEL,
        "effort": EFFORT, "runs": args.runs, "variants": ["rules", "auto", "forced"],
        "failures": failures, "skill_snapshot": _library_snapshot(),
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if failures:
        raise RuntimeError(f"{len(failures)} incomplete jobs")


def _summarize(suite: Path, out: Path) -> dict:
    """Reuse the output assertion engine and retain the per-trial audit trail."""
    sys.path.insert(0, str(ROOT / "cangjie-skill/scripts"))
    from run_output_evals import check_assertion, validate_suite

    cases = validate_suite(json.loads(suite.read_text(encoding="utf-8")))
    config = json.loads((out / "run.json").read_text(encoding="utf-8"))
    records = [json.loads(s) for s in (out / "runs.jsonl").read_text(encoding="utf-8").splitlines()]
    expected = {(c["case_id"], v, r) for c in cases for v in config["variants"]
                for r in range(1, config["runs"] + 1)}
    if (config["failures"] or not expected or len(records) != len(expected)
            or { (j["case_id"], j["variant"], j["run"]) for j in records } != expected
            or len({j["thread"] for j in records}) != len(records)):
        raise ValueError("记录不完整或会话重复，不能判分")
    checks = {c["case_id"]: c["assertions"] for c in cases}
    metrics = {}
    for variant in config["variants"]:
        group = [row for row in records if row["variant"] == variant]
        failures = []
        for row in group:
            cid = row["case_id"]
            folder = out / f"round-{row['run']}" / cid / variant
            text = (folder / "output.md").read_text(encoding="utf-8")
            if not all(check_assertion(a, text, folder) for a in checks[cid]):
                failures.append([cid, row["run"]])
        metrics[variant] = {
            "n": len(group), "mechanical_pass": len(group) - len(failures), "failures": failures,
            "median_seconds": statistics.median(row["elapsed_seconds"] for row in group),
            "tool_sessions": sum(bool(row["events"]) for row in group),
            "tokens": {k: sum(row["usage"][k] for row in group)
                       for k in ("input_tokens", "output_tokens", "cached_input_tokens")},
        }
    return metrics


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="mode", required=True)
    route = subs.add_parser("route")
    route.add_argument("tasks", type=Path)
    route.add_argument("out", type=Path)
    route.add_argument("--workers", type=int, default=4)
    route.add_argument("--rules-baseline", action="store_true")
    effect = subs.add_parser("effects")
    effect.add_argument("suite", type=Path)
    effect.add_argument("out", type=Path)
    effect.add_argument("--runs", type=int, default=3)
    effect.add_argument("--workers", type=int, default=4)
    scoring = subs.add_parser("score-effects")
    scoring.add_argument("suite", type=Path)
    scoring.add_argument("out", type=Path)
    args = parser.parse_args()
    if args.mode == "route":
        _run_routes(args)
    elif args.mode == "effects":
        _run_effects(args)
    else:
        print(json.dumps(_summarize(args.suite, args.out), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
