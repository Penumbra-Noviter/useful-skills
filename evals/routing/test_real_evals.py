"""Offline checks for the real-model pilot. Never call a provider in tests."""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

import run_real_evals as pilot

__all__ = []


def test_arms_share_prompt_and_preserve_repeats(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    calls = []

    def mock_cli(args, **kwargs):
        rules = any(s.startswith("skills.config=") for s in args)
        instructions = (kwargs["cwd"] / "AGENTS.md").read_text(encoding="utf-8")
        calls.append((kwargs["input"], rules, instructions))
        events = [
            {"type": "thread.started", "thread_id": str(len(calls))},
            {"type": "item.completed", "item": {"type": "agent_message", "phase": "final_answer",
                                                "text": str(len(calls))}},
            {"type": "turn.completed", "usage": {"input_tokens": 5, "cached_input_tokens": 1,
                                                 "output_tokens": 1}},
        ]
        return SimpleNamespace(returncode=0, stdout="\n".join(map(json.dumps, events)))

    monkeypatch.setattr(pilot.subprocess, "run", mock_cli)
    monkeypatch.setattr(pilot.tempfile, "tempdir", str(tmp_path))
    suite = tmp_path / "suite.json"
    suite.write_text(json.dumps({"target": "test", "output_cases": [
        {"case_id": "E03", "prompt": "same", "assertions": [{"kind": "contains", "value": "1"}]}
    ]}), encoding="utf-8")
    out = tmp_path / "experiment"
    pilot._run_effects(SimpleNamespace(out=out, runs=2, workers=1, suite=suite))
    assert [p for p, _, _ in calls] == ["same"] * 6
    assert sum(rules for _, rules, _ in calls) == 2
    assert sum("code-review" in text and "engineering" in text for _, _, text in calls) == 2
    assert len(list(out.rglob("output.md"))) == 6
    scores = pilot._summarize(suite, out)
    assert sum(v["mechanical_pass"] for v in scores.values()) == 1
    assert all(v["n"] == 2 and v["tokens"]["input_tokens"] == 10 for v in scores.values())
    runs = out / "runs.jsonl"
    rows = runs.read_text(encoding="utf-8").splitlines()
    runs.write_text("\n".join(rows[:-1] + rows[:1]), encoding="utf-8")
    with pytest.raises(ValueError, match="记录不完整"):
        pilot._summarize(suite, out)
