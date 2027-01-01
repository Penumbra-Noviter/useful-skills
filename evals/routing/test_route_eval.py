"""Regression checks for the benchmark, with synthetic observations only."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import route_eval as routing

__all__ = []


def _batch(tmp_path: Path) -> tuple[dict, list[dict]]:
    files = routing._catalog("repo")
    cases = routing._read_cases("repo", files)
    subset = {key: cases[key] for key in ("R004", "R079", "R101", "R119")}
    out = tmp_path / "blind"
    routing._prepare(out, subset, 2, "trace", "repo", files)
    tasks = [json.loads(s) for s in (out / "tasks.jsonl").read_text(encoding="utf-8").splitlines()]
    manifest = json.loads((out / "private.json").read_text(encoding="utf-8"))
    assert len(tasks) == 8
    assert all(set(t) == {"job", "prompt"} for t in tasks)
    assert {t["job"]: t["prompt"] for t in tasks} == {
        j["job"]: subset[j["case"]]["prompt"] for j in manifest["jobs"]
    }
    observed = {
        "R004": [["diagnosing-bugs"], ["engineering", "diagnosing-bugs"]],
        "R079": [["nature", "nature-reviewer"], ["agent-reach", "nature", "nature-statistics"]],
        "R101": [[], ["writing"]],
        "R119": [["agent-reach"], ["agent-reach"]],
    }
    results = [{"job": j["job"], "route": observed[j["case"]][j["run"] - 1]}
               for j in manifest["jobs"]]
    return manifest, results


def test_blind_scoring(tmp_path: Path) -> None:
    """A valid alternative is not an error. A detour may still reach the target."""
    manifest, results = _batch(tmp_path)
    report = routing._score(manifest, [json.dumps(r) for r in reversed(results)])
    assert report["counts"] == {
        "auto": {"n": 4, "first": 3, "target_read": 3, "miss_all": 0, "exact": 2},
        "none": {"n": 2, "false_trigger": 1},
        "probe": {"n": 2},
    }
    assert report["varying_cases"] == ["R004", "R079", "R101"]
    assert len(report["mismatches_and_probes"]) == 5


@pytest.mark.parametrize("error", ["omit", "repeat", "unknown", "absent", "string", "blank"])
def test_invalid_observation(tmp_path: Path, error: str) -> None:
    """Incomplete observations must never count as a no-skill decision."""
    manifest, rows = _batch(tmp_path)
    if error == "omit":
        rows.pop()
    elif error == "repeat":
        rows[-1] = rows[0]
    elif error == "unknown":
        rows[0]["job"] = "different-round"
    elif error == "absent":
        del rows[0]["route"]
    elif error == "string":
        rows[0]["route"] = "none"
    else:
        rows[0]["route"] = [""]
    with pytest.raises(ValueError):
        routing._score(manifest, [json.dumps(r) for r in rows])


def test_coverage_rejects_unlabelled_skill() -> None:
    """A newly discovered skill must be visible in the coverage gap."""
    catalog = routing._catalog("repo")
    with pytest.raises(ValueError, match="unlabelled"):
        routing._read_cases("repo", {**catalog, "unlabelled": Path("unused")})


def test_catalog_accepts_candidate_root(tmp_path: Path) -> None:
    skill = tmp_path / "candidate-skill"
    skill.mkdir()
    (skill / "SKILL.md").write_text(
        "---\nname: candidate-skill\ndescription: Candidate.\n---\n", encoding="utf-8"
    )
    catalog = routing._catalog("local", tmp_path)
    assert list(catalog) == ["candidate-skill"]


def test_prepare_records_candidate_revision(tmp_path: Path) -> None:
    skill = tmp_path / "candidate-skill"
    skill.mkdir()
    (skill / "SKILL.md").write_text(
        "---\nname: candidate-skill\ndescription: Candidate.\n---\n", encoding="utf-8"
    )
    catalog = routing._catalog("local", tmp_path)
    cases = {"R001": {"kind": "auto", "paths": [["candidate-skill"]], "prompt": "do it"}}
    out = tmp_path / "prepared"
    routing._prepare(out, cases, 1, "plan", "local", catalog, skill_root=tmp_path)
    manifest = json.loads((out / "private.json").read_text(encoding="utf-8"))
    assert manifest["catalog_root"] == str(tmp_path.resolve())
    assert manifest["revision"] is None
    assert list(manifest["files"]) == ["candidate-skill"]
