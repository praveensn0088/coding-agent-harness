
import pytest

from harness.skills.loader import load_skill


def test_load_bug_fix_skill():
    content = load_skill("bug_fix")

    assert "# Bug Fixing Skill" in content
    assert "## Workflow" in content
    assert "## Constraints" in content


def test_skill_contains_investigation_steps():
    content = load_skill("bug_fix")

    assert "Identify the likely root cause" in content
    assert "Run relevant unit tests" in content


def test_missing_skill():
    with pytest.raises(FileNotFoundError):
        load_skill("unknown_skill")


def test_empty_skill_name():
    with pytest.raises(ValueError):
        load_skill("")


def test_path_traversal_is_rejected():
    with pytest.raises(ValueError):
        load_skill("../../AGENTS")
