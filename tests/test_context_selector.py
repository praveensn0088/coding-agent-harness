
from pathlib import Path

from harness.context.selector import select_relevant_files, score_file, tokenize


def test_tokenize():
    tokens = tokenize("Fix Calculator Multiplication Bug")

    assert "calculator" in tokens
    assert "multiplication" in tokens
    assert "bug" in tokens


def test_score_file():
    task_tokens = tokenize("calculator")

    score = score_file(
        task_tokens,
        Path("workspace/sample_app/calculator.py"),
    )

    assert score > 0


def test_select_relevant_files():
    files = [
        Path("workspace/sample_app/calculator.py"),
        Path("workspace/sample_app/test_calculator.py"),
    ]

    selected = select_relevant_files(
        task="test calculator",
        files=files,
    )

    assert selected[0].name == "test_calculator.py"


def test_no_relevant_files():
    files = [
        Path("workspace/sample_app/calculator.py"),
        Path("workspace/sample_app/test_calculator.py"),
    ]

    selected = select_relevant_files(
        task="implement payment gateway",
        files=files,
    )

    assert selected == []
