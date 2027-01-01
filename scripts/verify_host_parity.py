#!/usr/bin/env python3
"""Verify that dsh, ZCode, and Codex expose the same tracked skills and descriptions.

Checks:
1. Every tracked top-level skill has a full description visible under all three host caps:
   dsh 500 chars, Codex full, ZCode 250-char catalog line.
2. dsh model-visible set (SKILL.md disable-model-invocation) equals Codex visible set
   (agents/openai.yaml policy.allow_implicit_invocation).
3. ZCode CLI (if available) parses every tracked skill with the same name and
   description, and its configured skills.metadataBudget covers the full catalog.
4. Codex feature omit_skill_descriptions is disabled in active config.
5. The installed skill-policy plugin enforces the same policy inside ZCode: every
   explicit-only skill is denied when the model loads it unprompted, allowed after the
   user names it in the same turn, and every model-visible skill is never blocked.
   Pass --no-zcode-policy to downgrade this check to a skip.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FRONTMATTER_RE = re.compile(r"^---\r?\n(.*?)\r?\n---", re.S)
DEFAULT_ZCODE_CLI = Path(r"D:/Desktop/Zcode/resources/glm/zcode.cjs")
POLICY_HOOK_GLOB = "*/skill-policy/*/hooks/skill-policy.mjs"
POLICY_SESSION = "sess_host_parity"


def _norm(value: object) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()


def _top_level_skills() -> list[Path]:
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    others = subprocess.check_output(
        ["git", "ls-files", "--others", "--exclude-standard", "-z"], cwd=ROOT
    ).decode().split("\0")
    paths = {
        p for p in tracked + others
        if p and p.count("/") == 1 and p.endswith("/SKILL.md")
    }
    return [ROOT / p for p in sorted(paths)]


def _frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8-sig")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"{path}: missing frontmatter")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: frontmatter not mapping")
    return data


def _codex_policy_allowed(skill_dir: Path) -> bool:
    yaml_path = skill_dir / "agents" / "openai.yaml"
    if not yaml_path.is_file():
        return True
    data = yaml.safe_load(yaml_path.read_text(encoding="utf-8")) or {}
    policy = data.get("policy") if isinstance(data, dict) else None
    value = policy.get("allow_implicit_invocation") if isinstance(policy, dict) else None
    return value is not False


def _zcode_catalog(cli: Path) -> list[dict]:
    if not cli.is_file():
        raise FileNotFoundError(f"ZCode CLI not found: {cli}")
    node = shutil.which("node") or "node"
    raw = subprocess.check_output(
        [node, str(cli), "skills", "list", "--json"],
        cwd=ROOT, encoding="utf-8", errors="replace",
    )
    data = json.loads(raw)
    return data.get("skills", []), data.get("diagnostics", [])


def _zcode_line(item: dict, max_len: int = 250) -> str:
    desc = _norm(item.get("description"))
    when = _norm(item.get("whenToUse") or item.get("when_to_use"))
    text = f"{desc} - {when}" if when else desc
    return text if len(text) <= max_len else text[: max_len - 1] + "..."


def _zcode_config_path() -> Path:
    home = Path(os.environ.get("USERPROFILE") or os.environ.get("HOME") or str(Path.home()))
    return home / ".zcode" / "cli" / "config.json"


def _codex_config_path() -> Path:
    home = Path(os.environ.get("CODEX_HOME") or (Path.home() / ".codex"))
    return home / "config.toml"


def _walk_strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _walk_strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _walk_strings(item)


def _codex_prompt_entries() -> dict[str, tuple[str, str]]:
    codex = shutil.which("codex")
    if not codex:
        raise FileNotFoundError("codex CLI not found")
    raw = subprocess.check_output(
        [codex, "debug", "prompt-input", "hi"], cwd=ROOT, encoding="utf-8",
        errors="replace",
    )
    data = json.loads(raw)
    texts = [
        s for s in _walk_strings(data)
        if "### Available skills" in s and "(file: r" in s
    ]
    if not texts:
        raise ValueError("Codex prompt-input did not contain the skills catalog")
    text = max(texts, key=len)
    entries: dict[str, tuple[str, str]] = {}
    for line in text.splitlines():
        match = re.match(r"^- (\S+): (.*) \(file: ([^)]+)\)$", line)
        if not match:
            continue
        name, desc, path = match.groups()
        parts = path.replace(chr(92), "/").split("/")
        if "dsh" in parts:
            index = parts.index("dsh")
            if len(parts) == index + 3 and parts[-1] == "SKILL.md":
                entries[parts[index + 1]] = (name, _norm(desc))
    return entries


def _zcode_policy_hook(explicit: Path | None) -> Path:
    if explicit is not None:
        if not explicit.is_file():
            raise FileNotFoundError(f"skill-policy hook not found: {explicit}")
        return explicit
    home = Path(os.environ.get("USERPROFILE") or os.environ.get("HOME") or str(Path.home()))
    cache = home / ".zcode" / "cli" / "plugins" / "cache"
    candidates = list(cache.glob(POLICY_HOOK_GLOB))
    if not candidates:
        raise FileNotFoundError(
            f"skill-policy plugin hook not installed under {cache}; install "
            "skill-policy@dev-zcode-plugins or pass --skill-policy-hook"
        )

    def version_key(path: Path) -> tuple[int, ...]:
        digits = re.findall(r"\d+", path.parents[1].name)
        return tuple(int(part) for part in digits)

    return max(candidates, key=version_key)


def _policy_payload(kind: str, skill: str, turn: str) -> dict:
    if kind == "prompt":
        return {
            "hookEventName": "UserPromptSubmit",
            "prompt": f"/{skill} parity check",
            "session_id": POLICY_SESSION,
            "turnId": turn,
        }
    return {
        "hookEventName": "PreToolUse",
        "tool_name": "Skill",
        "tool_input": {"skill": skill},
        "session_id": POLICY_SESSION,
        "turnId": turn,
    }


def _run_policy_hook(node: str, hook: Path, payload: dict, env: dict) -> dict | None:
    proc = subprocess.run(
        [node, str(hook)],
        input=json.dumps(payload),
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        timeout=60,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"hook exited {proc.returncode}: {(proc.stderr or '').strip()[:200]}")
    stdout = (proc.stdout or "").strip()
    return json.loads(stdout) if stdout else None


def _zcode_policy_probe(docs: dict[str, dict], hook: Path) -> list[str]:
    """Drive the installed hook over every tracked skill and check the verdicts."""
    errors: list[str] = []
    node = shutil.which("node") or "node"
    visible = sorted(slug for slug, info in docs.items() if info["dsh_allowed"])
    explicit = sorted(slug for slug, info in docs.items() if not info["dsh_allowed"])
    with tempfile.TemporaryDirectory(prefix="zcode-skill-policy-") as tmp:
        env = {
            **os.environ,
            "SKILL_POLICY_ROOTS": str(ROOT),
            "ZCODE_PLUGIN_DATA": tmp,
            "ZCODE_PROJECT_DIR": str(Path(tmp) / "no-project"),
        }
        for slug in visible:
            skill = docs[slug]["name"] or slug
            if _run_policy_hook(node, hook, _policy_payload("tool", skill, f"turn_visible_{slug}"), env):
                errors.append(f"ZCode policy: model-visible skill {slug} was blocked")
        for slug in explicit:
            skill = docs[slug]["name"] or slug
            turn = f"turn_policy_{slug}"
            blocked = _run_policy_hook(node, hook, _policy_payload("tool", skill, turn), env)
            decision = ((blocked or {}).get("hookSpecificOutput") or {}).get("permissionDecision")
            if decision != "deny":
                errors.append(
                    f"ZCode policy: explicit-only skill {slug} was not denied "
                    f"(decision={decision!r})"
                )
                continue
            _run_policy_hook(node, hook, _policy_payload("prompt", skill, turn), env)
            allowed = _run_policy_hook(node, hook, _policy_payload("tool", skill, turn), env)
            if allowed is not None:
                errors.append(
                    f"ZCode policy: explicit-only skill {slug} stayed blocked after the user named it"
                )
    return errors



def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zcode-cli", type=Path,
                        default=Path(os.environ.get("ZCODE_CLI", DEFAULT_ZCODE_CLI)))
    parser.add_argument("--skill-policy-hook", type=Path, default=None,
                        help="Path to the installed skill-policy hook script "
                             "(default: newest under ~/.zcode/cli/plugins/cache)")
    parser.add_argument("--no-zcode-policy", action="store_true",
                        help="Skip the ZCode policy assertion instead of failing on it")
    args = parser.parse_args()

    errors: list[str] = []
    docs: dict[str, dict] = {}
    for path in _top_level_skills():
        data = _frontmatter(path)
        slug = path.parent.name
        desc = _norm(data.get("description"))
        when = _norm(data.get("when_to_use"))
        disabled = data.get("disable-model-invocation") is True
        codex_allowed = _codex_policy_allowed(path.parent)
        docs[slug] = {
            "path": path,
            "name": data.get("name"),
            "description": desc,
            "when_to_use": when,
            "dsh_allowed": not disabled,
            "codex_allowed": codex_allowed,
        }
        if not desc:
            errors.append(f"{slug}: empty description")
        if len(desc) > 250:
            errors.append(f"{slug}: description {len(desc)} > 250 (ZCode catalog cap)")
        if len(desc) > 500:
            errors.append(f"{slug}: description {len(desc)} > 500 (dsh catalog cap)")
        line = f"{desc} - {when}" if when else desc
        rendered = line if len(line) <= 250 else line[:249] + "..."
        if not rendered.startswith(desc):
            errors.append(f"{slug}: ZCode catalog line truncates description")
        if docs[slug]["dsh_allowed"] != codex_allowed:
            errors.append(
                f"{slug}: dsh model-visible={docs[slug]['dsh_allowed']} != "
                f"Codex visible={codex_allowed}"
            )

    dsh_set = {s for s, d in docs.items() if d["dsh_allowed"]}
    codex_set = {s for s, d in docs.items() if d["codex_allowed"]}

    # Codex: descriptions must be visible in the initial skill list.
    codex_config = _codex_config_path()
    if not codex_config.is_file():
        errors.append(f"Codex config not found: {codex_config}")
    else:
        parsed = tomllib.loads(codex_config.read_text(encoding="utf-8"))
        feature = (parsed.get("features") or {}).get("omit_skill_descriptions")
        if feature is not False:
            errors.append(
                f"Codex config {codex_config} needs [features] omit_skill_descriptions = false "
                f"(current: {feature!r}; default true hides descriptions)"
            )
    try:
        codex_entries = _codex_prompt_entries()
        for slug, info in docs.items():
            if info["codex_allowed"]:
                entry = codex_entries.get(slug)
                if entry is None:
                    errors.append(f"Codex prompt: missing visible skill {slug}")
                    continue
                name, desc = entry
                if name != info["name"]:
                    errors.append(
                        f"Codex prompt: {slug} name mismatch: {name!r} != {info['name']!r}"
                    )
                if desc != info["description"]:
                    errors.append(
                        f"Codex prompt: {slug} description mismatch: "
                        f"{len(desc)} vs {len(info['description'])} chars"
                    )
            elif slug in codex_entries:
                errors.append(f"Codex prompt: hidden skill {slug} is still listed")
        print(f"Codex prompt entries (repo): {sum(1 for s in docs if s in codex_entries)}")
    except Exception as exc:  # noqa: BLE001 - report all parity failures
        errors.append(f"Codex prompt verification failed: {exc}")

    # ZCode: actual CLI parse + budget check.
    zcode_entries_by_path: dict[Path, dict] = {}
    zcode_total = 0
    zcode_count = 0
    try:
        entries, diagnostics = _zcode_catalog(args.zcode_cli)
        if diagnostics:
            errors.append(f"ZCode diagnostics: {len(diagnostics)} issue(s)")
        for item in entries:
            path = Path(str(item.get("path", ""))).resolve()
            zcode_entries_by_path[path] = item
            zcode_total += len(f"- {item.get('qualifiedName') or item.get('name')}: "
                               f"{_zcode_line(item)} (file: {item.get('path')})")
            zcode_count += 1
        for slug, info in docs.items():
            resolved = info["path"].resolve()
            item = zcode_entries_by_path.get(resolved)
            if item is None:
                errors.append(f"ZCode: missing tracked skill {slug} ({resolved})")
                continue
            if item.get("name") != info["name"]:
                errors.append(
                    f"ZCode: {slug} name mismatch: {item.get('name')!r} != {info['name']!r}"
                )
            zdesc = _norm(item.get("description"))
            if zdesc != info["description"]:
                errors.append(
                    f"ZCode: {slug} description mismatch: "
                    f"{len(zdesc)} vs {len(info['description'])} chars"
                )
    except Exception as exc:  # noqa: BLE001 - report all parity failures
        errors.append(f"ZCode verification failed: {exc}")

    zcode_config = _zcode_config_path()
    budget = 20000
    if zcode_config.is_file():
        cfg = json.loads(zcode_config.read_text(encoding="utf-8"))
        budget = (cfg.get("skills") or {}).get("metadataBudget", budget)
    else:
        errors.append(f"ZCode config not found: {zcode_config}")
    if zcode_total and zcode_total > budget:
        errors.append(
            f"ZCode skills.metadataBudget={budget} < catalog length {zcode_total}; "
            f"ZCode falls back to name/path-only listing"
        )

    print(f"tracked top-level skills: {len(docs)}")
    print(f"dsh model-visible: {len(dsh_set)}")
    print(f"Codex model-visible: {len(codex_set)}")
    if dsh_set != codex_set:
        errors.append(f"visible-set drift: dsh-only={sorted(dsh_set-codex_set)} "
                      f"codex-only={sorted(codex_set-dsh_set)}")
    print(f"ZCode listed entries: {zcode_count}; estimated catalog chars: {zcode_total}; "
          f"metadataBudget: {budget}")
    print(f"Codex omit_skill_descriptions: "
          f"{(tomllib.loads(codex_config.read_text(encoding='utf-8')).get('features') or {}).get('omit_skill_descriptions') if codex_config.is_file() else 'missing'}")
    explicit_only = sorted(set(docs) - dsh_set)
    print(f"explicit-only skills: {len(explicit_only)}")

    # ZCode: the skill-policy plugin must enforce the same split at call time.
    if args.no_zcode_policy:
        print("ZCode policy: skipped (--no-zcode-policy)")
    else:
        try:
            hook = _zcode_policy_hook(args.skill_policy_hook)
            policy_errors = _zcode_policy_probe(docs, hook)
            errors.extend(policy_errors)
            print(f"ZCode policy ({hook}): {len(dsh_set)} visible allowed, "
                  f"{len(explicit_only)} explicit-only gated "
                  f"{'OK' if not policy_errors else f'incomplete ({len(policy_errors)} mismatch(es))'}")
        except Exception as exc:  # noqa: BLE001 - report all parity failures
            errors.append(f"ZCode policy verification failed: {exc}")

    if errors:
        print(f"\nFAILED ({len(errors)}):")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("\nPASS: dsh/Codex policy and description parity; "
          "ZCode parse, catalog coverage, and skill-policy enforcement")
    return 0


if __name__ == "__main__":
    sys.exit(main())
