
import re
from pathlib import Path

from harness.context.discovery import discover_project_files


def tokenize(text: str) -> set[str]:
    """Convert text into lowercase searchable tokens."""
    return set(re.findall(r"[a-zA-Z0-9]+", text.lower()))


def score_file(task_tokens: set[str], file_path: Path) -> int:
    """Calculate deterministic relevance score for a file."""
    path_tokens = tokenize(str(file_path.parent))
    file_name_tokens = tokenize(file_path.stem)

    # Filename matches are more valuable than directory matches.
    score = len(task_tokens & file_name_tokens) * 3

    # Path matches provide additional relevance.
    score += len(task_tokens & path_tokens)

    return score


def select_relevant_files(
    task: str,
    files: list[Path] | None = None,
    max_files: int = 5,
) -> list[Path]:
    """Rank discovered files according to task keyword relevance."""

    if files is None:
        files = discover_project_files()

    task_tokens = tokenize(task)

    scored_files = [
        (file_path, score_file(task_tokens, file_path))
        for file_path in files
    ]

    # Highest score first. Path is used for deterministic tie-breaking.
    scored_files.sort(
        key=lambda item: (-item[1], str(item[0]).lower())
    )

    # Return only files that have a positive relevance score.
    relevant_files = [
        file_path
        for file_path, score in scored_files
        if score > 0
    ]

    return relevant_files[:max_files]