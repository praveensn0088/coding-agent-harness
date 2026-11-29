
from pathlib import Path

from langchain.tools import tool

from harness.context.reader import EXCLUDED_DIRS, WORKSPACE_ROOT
from harness.tools.permissions import has_permission

@tool
def list_files(directory: str = ".") -> list[str]:
    """List files and directories inside the agent workspace.

    Use this tool to inspect project structure and locate source files.
    """

    if not has_permission("read"):
        return ["Error: Read permission denied."]

    target = (WORKSPACE_ROOT / directory).resolve()

    # Security: prevent access outside workspace
    if not target.is_relative_to(WORKSPACE_ROOT):
        return ["Error: Access outside workspace is not allowed."]

    if not target.exists():
        return [f"Error: Directory not found: {directory}"]

    if not target.is_dir():
        return [f"Error: Not a directory: {directory}"]

    results = []

    for item in sorted(target.iterdir()):
        if item.name in EXCLUDED_DIRS:
            continue

        relative_path = item.relative_to(WORKSPACE_ROOT)

        if item.is_dir():
            results.append(f"{relative_path}/")
        else:
            results.append(str(relative_path))

    return results
