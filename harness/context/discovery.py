
from pathlib import Path

from harness.context.loader import PROJECT_ROOT

# Directories that should never be scanned.
EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    "node_modules",
    ".pytest_cache",
    ".mypy_cache",
}

# Start with Python files only. We can expand this later.
ALLOWED_EXTENSIONS = {".py"}

def discover_project_files(
    target_dir: str = "workspace/sample_app",
) -> list[Path]:
    """Discover eligible project files and return paths relative to project root."""

    target_path = (PROJECT_ROOT / target_dir).resolve()

    # Ensure scanning stays inside the project.
    if not target_path.is_relative_to(PROJECT_ROOT.resolve()):
        raise ValueError("Target directory must be inside the project root.")

    if not target_path.exists():
        raise FileNotFoundError(f"Target directory not found: {target_path}")

    if not target_path.is_dir():
        raise NotADirectoryError(f"Target path is not a directory: {target_path}")

    discovered_files = []

    for file_path in target_path.rglob("*"):
        if not file_path.is_file():
            continue

        # Ignore files inside excluded directories.
        if any(part in EXCLUDED_DIRS for part in file_path.parts):
            continue

        if file_path.suffix.lower() not in ALLOWED_EXTENSIONS:
            continue

        discovered_files.append(
            file_path.relative_to(PROJECT_ROOT)
        )

    return sorted(discovered_files)
