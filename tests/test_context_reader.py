
from pathlib import Path

import pytest

from harness.context.reader import is_safe_file, read_file


def test_read_calculator_file():
    file_path = Path("workspace/sample_app/calculator.py")

    content = read_file(file_path)

    assert "def add" in content
    assert "def multiply" in content


def test_reject_file_outside_workspace():
    file_path = Path("AGENTS.md")

    assert is_safe_file(file_path) is False


def test_reject_env_file():
    file_path = Path("workspace/.env")

    assert is_safe_file(file_path) is False


def test_reject_unsupported_extension(tmp_path):
    file_path = tmp_path / "notes.txt"
    file_path.write_text("Some content", encoding="utf-8")

    assert is_safe_file(file_path) is False


def test_reject_oversized_file(tmp_path, monkeypatch):
    import harness.context.reader as reader

    workspace = tmp_path / "workspace"
    workspace.mkdir()

    file_path = workspace / "large.py"
    file_path.write_text("x" * 100, encoding="utf-8")

    monkeypatch.setattr(reader, "WORKSPACE_ROOT", workspace.resolve())
    monkeypatch.setattr(reader, "MAX_FILE_SIZE_BYTES", 50)

    assert is_safe_file(file_path) is False


def test_read_rejected_file_raises_error():
    file_path = Path("AGENTS.md")

    with pytest.raises(ValueError):
        read_file(file_path)


from harness.context.reader import (
    estimate_tokens,
    read_selected_files,
)


def test_estimate_tokens():
    content = "a" * 400

    assert estimate_tokens(content) == 100


def test_read_selected_files_respects_budget(tmp_path, monkeypatch):
    import harness.context.reader as reader

    workspace = tmp_path / "workspace"
    workspace.mkdir()

    file_one = workspace / "first.py"
    file_two = workspace / "second.py"
    file_three = workspace / "third.py"

    file_one.write_text("a" * 400, encoding="utf-8")
    file_two.write_text("b" * 800, encoding="utf-8")
    file_three.write_text("c" * 200, encoding="utf-8")

    monkeypatch.setattr(reader, "WORKSPACE_ROOT", workspace.resolve())

    selected = read_selected_files(
        [file_one, file_two, file_three],
        max_tokens=150,
    )

    assert str(file_one) in selected
    assert str(file_two) not in selected
    assert str(file_three) in selected

    total_tokens = sum(
        estimate_tokens(content) for content in selected.values()
    )

    assert total_tokens <= 150
