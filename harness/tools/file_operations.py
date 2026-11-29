
from pathlib import Path

from langchain.tools import tool

from harness.context.reader import (
    EXCLUDED_DIRS,
    WORKSPACE_ROOT,
)
from harness.tools.permissions import has_permission

MAX_WRITE_SIZE_BYTES = 50 * 1024


@tool
def write_file(
    file_path: str,
    content: str,
    overwrite: bool = False,
) -> str:
    """Create or update a Python source file inside the agent workspace.

    Existing files cannot be overwritten unless overwrite=True.
    """

    target = (WORKSPACE_ROOT / file_path).resolve()

    # Security: restrict writes to workspace
    if not target.is_relative_to(WORKSPACE_ROOT):
        return "Error: Access outside workspace is not allowed."

    # Restrict file types
    if target.suffix.lower() != ".py":
        return "Error: Only Python (.py) files are allowed."

    if target.exists():
        if not overwrite:
            return "Error: File already exists. Set overwrite=True to update it."

        if not has_permission("overwrite"):
            return "Error: Overwrite permission denied."

    elif not has_permission("write"):
        return "Error: Write permission denied."
    
    
    if not file_path.strip():
        return "Error: File path cannot be empty."


    # Prevent writes inside excluded directories
    if any(part in EXCLUDED_DIRS for part in target.parts):
        return "Error: Writing inside excluded directories is not allowed."

    # Enforce content size limit
    content_size = len(content.encode("utf-8"))

    if content_size > MAX_WRITE_SIZE_BYTES:
        return "Error: File content exceeds the 50 KB limit."

    # Create parent directories if required
    target.parent.mkdir(parents=True, exist_ok=True)

    # Recheck after directory creation
    target = target.resolve()

    if not target.is_relative_to(WORKSPACE_ROOT):
        return "Error: Access outside workspace is not allowed."

    if target.exists() and not overwrite:
        return "Error: File already exists. Set overwrite=True to update it."

    target.write_text(content, encoding="utf-8")

    return f"Successfully {'updated' if overwrite else 'created'}: {target.relative_to(WORKSPACE_ROOT)}"
