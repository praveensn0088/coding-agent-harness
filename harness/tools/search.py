
from pathlib import Path

from langchain.tools import tool

from harness.context.reader import (
    ALLOWED_EXTENSIONS,
    EXCLUDED_DIRS,
    WORKSPACE_ROOT,
)
from harness.tools.permissions import has_permission


@tool
def search_code(query: str, directory: str = ".") -> list[str]:
    """Search source files for a text query.

    Returns matching file paths, line numbers, and source lines.
    Use this tool to find functions, classes, variables, or code references.
    """

    if not has_permission("read"):
        return ["Error: Read permission denied."]
    
    if not query.strip():
        return ["Error: Search query cannot be empty."]

    target = (WORKSPACE_ROOT / directory).resolve()

    # Security: restrict search to workspace
    if not target.is_relative_to(WORKSPACE_ROOT):
        return ["Error: Access outside workspace is not allowed."]

    if not target.exists():
        return [f"Error: Directory not found: {directory}"]

    if not target.is_dir():
        return [f"Error: Not a directory: {directory}"]

    results = []

    for file_path in sorted(target.rglob("*")):
        if not file_path.is_file():
            continue

        if any(part in EXCLUDED_DIRS for part in file_path.parts):
            continue

        if file_path.suffix.lower() not in ALLOWED_EXTENSIONS:
            continue

        try:
            content = file_path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue

        for line_number, line in enumerate(content.splitlines(), start=1):
            if query.lower() in line.lower():
                relative_path = file_path.relative_to(WORKSPACE_ROOT)

                results.append(
                    f"{relative_path}:{line_number}: {line.strip()}"
                )

    if not results:
        return [f"No matches found for: {query}"]

    return results
