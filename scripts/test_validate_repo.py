from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import validate_repo


class FakeState:
    def __init__(self, files: dict[str, str]) -> None:
        self.files = files
        self.paths = set(files)

    def exists(self, path: str) -> bool:
        return path in self.files

    def read(self, path: str) -> str:
        return self.files[path]


def base_files() -> dict[str, str]:
    return {
        "README.md": "| `alpha` | does alpha |\n",
        "ask-matt/SKILL.md": (
            "---\nname: ask-matt\ndescription: Router.\n---\n\n- **`/alpha`**: does alpha\n"
        ),
        "SKILL_MAP.md": (
            "# map\n\n| **ask-matt** | router |\n| **alpha** | does alpha |\n\n"
            "## 相对旧版的变更\n\n- history alpha\n"
        ),
        "alpha/SKILL.md": "---\nname: alpha\ndescription: Does the alpha task.\n---\n\n# Alpha\n",
    }


def test_valid_base_has_no_errors() -> None:
    assert validate_repo.validate(FakeState(base_files())) == []


def test_unquoted_colon_in_description_fails_strict_yaml() -> None:
    files = base_files()
    files["alpha/SKILL.md"] = "---\nname: alpha\ndescription: Use when split: on rename.\n---\n"
    errors = validate_repo.validate(FakeState(files))
    assert any("YAML" in e for e in errors)


def test_implicit_policy_missing_yaml_fails_when_disabled() -> None:
    files = base_files()
    files["alpha/SKILL.md"] = (
        "---\nname: alpha\ndescription: Does alpha.\ndisable-model-invocation: true\n---\n"
    )
    errors = validate_repo.validate(FakeState(files))
    assert any("调用策略不一致" in e for e in errors)


def test_implicit_policy_yaml_matches_when_both_disabled() -> None:
    files = base_files()
    files["alpha/SKILL.md"] = (
        "---\nname: alpha\ndescription: Does alpha.\ndisable-model-invocation: true\n---\n"
    )
    files["alpha/agents/openai.yaml"] = (
        "interface:\n  display_name: Alpha\npolicy:\n  allow_implicit_invocation: false\n"
    )
    assert validate_repo.validate(FakeState(files)) == []


def test_allowed_skill_with_yaml_false_fails() -> None:
    files = base_files()
    files["alpha/agents/openai.yaml"] = "policy:\n  allow_implicit_invocation: false\n"
    errors = validate_repo.validate(FakeState(files))
    assert any("调用策略不一致" in e for e in errors)


def test_description_over_limit_fails() -> None:
    files = base_files()
    files["alpha/SKILL.md"] = f"---\nname: alpha\ndescription: {'x' * 251}\n---\n"
    errors = validate_repo.validate(FakeState(files))
    assert any("跨宿主目录上限" in e for e in errors)


def test_disabled_description_over_limit_also_fails() -> None:
    files = base_files()
    files["alpha/SKILL.md"] = (
        "---\nname: alpha\ndescription: " + "x" * 251 + "\ndisable-model-invocation: true\n---\n"
    )
    files["alpha/agents/openai.yaml"] = "policy:\n  allow_implicit_invocation: false\n"
    errors = validate_repo.validate(FakeState(files))
    assert any("跨宿主目录上限" in e for e in errors)


def test_when_to_use_must_not_truncate_description() -> None:
    files = base_files()
    files["alpha/SKILL.md"] = (
        "---\nname: alpha\ndescription: " + "x" * 250 + "\nwhen_to_use: " + "y" * 10 + "\n---\n"
    )
    errors = validate_repo.validate(FakeState(files))
    assert any("ZCode 目录行" in e for e in errors)


def test_alias_requires_documented_name_and_allows_it() -> None:
    files = base_files()
    files["nature-proposal-writer/SKILL.md"] = (
        "---\nname: researchwrite\ndescription: Proposal writer.\n---\n"
    )
    files["SKILL_MAP.md"] = "# map\n| **nature-proposal-writer** | researchwrite |\n"
    errors = validate_repo.validate(FakeState(files))
    assert any("兼容名" in e for e in errors)
    files["README.md"] = "| `nature-proposal-writer` | `researchwrite` |\n"
    files["ask-matt/SKILL.md"] = "- `/nature-proposal-writer` (`/researchwrite`)\n"
    errors = validate_repo.validate(FakeState(files))
    assert not any("兼容名" in e for e in errors)


def test_unexpected_name_mismatch_fails() -> None:
    files = base_files()
    files["alpha/SKILL.md"] = "---\nname: beta\ndescription: Does alpha.\n---\n"
    errors = validate_repo.validate(FakeState(files))
    assert any("与目录" in e for e in errors)


def test_nested_relative_path_must_exist() -> None:
    files = base_files()
    files["top/mod/crawl/SKILL.md"] = (
        "---\nname: top-crawl\ndescription: Crawl module.\n---\n\nSee `references/missing.md`.\n"
    )
    errors = validate_repo.validate(FakeState(files))
    assert any("相对路径" in e for e in errors)

    files["top/mod/crawl/SKILL.md"] = (
        "---\nname: top-crawl\ndescription: Crawl module.\n---\n\nSee `../../references/a.md`.\n"
    )
    files["top/references/a.md"] = "ok\n"
    assert validate_repo.validate(FakeState(files)) == []


def test_skill_map_missing_current_top_level_skill_fails() -> None:
    files = base_files()
    files["SKILL_MAP.md"] = "# map\n\n## 相对旧版的变更\n"
    errors = validate_repo.validate(FakeState(files))
    assert any("SKILL_MAP.md" in e and "alpha" in e for e in errors)


def test_deleted_slug_residue_is_reported() -> None:
    errors = validate_repo.validate(FakeState(base_files()), deleted_slugs=["alpha"])
    assert any("README.md" in e for e in errors)
    assert any("ask-matt/SKILL.md" in e for e in errors)
    assert any("SKILL_MAP.md" in e for e in errors)
