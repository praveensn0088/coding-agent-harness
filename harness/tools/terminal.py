
import subprocess

from langchain.tools import tool

from harness.context.reader import WORKSPACE_ROOT
from harness.tools.permissions import has_permission

ALLOWED_COMMANDS = {
    "python -m pytest",
    "python -m scripts.test_filesystem_tool",
    "python -m scripts.test_search_tool",
    "python -m scripts.test_file_operations",
}

COMMAND_TIMEOUT_SECONDS = 30
PYTHON_EXECUTABLE = WORKSPACE_ROOT.parent / ".venv" / "Scripts" / "python.exe"

@tool
def run_command(command: str) -> str:
    """Run an approved Python or pytest command inside the workspace.

    Only predefined commands are allowed.
    """
    if not has_permission("execute"):
        return "Error: Execute permission denied."
    
    normalized_command = " ".join(command.strip().split())

    if normalized_command not in ALLOWED_COMMANDS:
        return "Error: Command is not allowed."

    try:
        command_parts = normalized_command.split()

        if command_parts[0] == "python":
            command_parts[0] = str(PYTHON_EXECUTABLE)

        result = subprocess.run(
            args=command_parts,
            cwd=WORKSPACE_ROOT.parent,
            capture_output=True,
            text=True,
            timeout=COMMAND_TIMEOUT_SECONDS,
            shell=False,
            check=False,
        )

        output = result.stdout
        errors = result.stderr

        response = (
            f"Exit code: {result.returncode}\n"
            f"STDOUT:\n{output}\n"
            f"STDERR:\n{errors}"
        )

        return response

    except subprocess.TimeoutExpired:
        return "Error: Command execution timed out."

    except OSError as exc:
        return f"Error executing command: {exc}"
