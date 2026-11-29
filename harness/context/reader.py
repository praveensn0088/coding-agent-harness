
from pathlib import Path

from harness.context.loader import PROJECT_ROOT


WORKSPACE_ROOT = (PROJECT_ROOT / "workspace").resolve()

EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    "node_modules",
    ".pytest_cache",
    ".mypy_cache",
}

EXCLUDED_FILES = {
    ".env",
    "id_rsa",
    "id_ed25519",
}

ALLOWED_EXTENSIONS = {".py"}

MAX_FILE_SIZE_BYTES = 50 * 1024


def is_safe_file(file_path: Path) -> bool:
    """Check whether a file is eligible for reading."""

    resolved_path = file_path.resolve()

    # File must remain inside the workspace.
    if not resolved_path.is_relative_to(WORKSPACE_ROOT):
        return False

    if not resolved_path.is_file():
        return False

    # Exclude generated and dependency directories.
    if any(part in EXCLUDED_DIRS for part in resolved_path.parts):
        return False

    # Exclude known sensitive filenames.
    if resolved_path.name in EXCLUDED_FILES:
        return False

    if resolved_path.name.startswith(".env."):
        return False

    # Only allow supported source files.
    if resolved_path.suffix.lower() not in ALLOWED_EXTENSIONS:
        return False

    # Enforce individual file size limit.
    if resolved_path.stat().st_size > MAX_FILE_SIZE_BYTES:
        return False

    return True


def read_file(file_path: Path) -> str:
    """Read an eligible UTF-8 source file."""

    resolved_path = file_path.resolve()

    if not is_safe_file(resolved_path):
        raise ValueError(f"File is not eligible for reading: {file_path}")

    return resolved_path.read_text(encoding="utf-8")


MAX_CONTEXT_TOKENS = 3000


def estimate_tokens(content: str) -> int:
    """Estimate token count using a simple character-based approximation."""
    return max(1, len(content) // 4)


def read_selected_files(
    selected_files: list[Path],
    max_tokens: int = MAX_CONTEXT_TOKENS,
) -> dict[str, str]:
    """Read selected files while respecting the total context budget."""

    context = {}
    total_tokens = 0

    for file_path in selected_files:
        content = read_file(file_path)
        estimated_tokens = estimate_tokens(content)

        if total_tokens + estimated_tokens > max_tokens:
            continue

        context[str(file_path)] = content
        total_tokens += estimated_tokens

    return context
