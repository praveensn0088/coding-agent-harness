
import subprocess
import sys
from pathlib import Path


def run_tests(
    test_path: str = "tests",
    timeout: int = 300,
) -> dict:
    """
    Execute pytest and return a structured test result.
    """

    project_root = Path(__file__).resolve().parents[2]
    target_path = (project_root / test_path).resolve()

    result = {
        "sensor": "test_execution",
        "status": "passed",
        "errors": [],
        "details": "",
        "return_code": None,
    }

    # Ensure the test target stays inside the project.
    if not target_path.is_relative_to(project_root):
        result["status"] = "failed"
        result["errors"].append("Test path is outside the project workspace.")
        result["details"] = "Test execution rejected."
        return result

    if not target_path.exists():
        result["status"] = "failed"
        result["errors"].append(f"Test path not found: {test_path}")
        result["details"] = "Test execution could not start."
        return result

    try:
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                str(target_path),
                "-v",
            ],
            cwd=project_root,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )

        result["return_code"] = completed.returncode

        if completed.returncode == 0:
            result["details"] = "All automated tests passed."
        elif completed.returncode == 1:
            result["status"] = "failed"
            result["errors"].append(
                completed.stdout[-5000:]
                or "One or more tests failed."
            )
            result["details"] = "Automated tests failed."
        else:
            result["status"] = "failed"
            result["errors"].append(
                completed.stderr[-5000:]
                or completed.stdout[-5000:]
                or f"Pytest exited with code {completed.returncode}."
            )
            result["details"] = "Test execution encountered an error."

    except subprocess.TimeoutExpired:
        result["status"] = "failed"
        result["errors"].append(
            f"Test execution exceeded the {timeout}-second timeout."
        )
        result["details"] = "Automated test execution timed out."

    except OSError as exc:
        result["status"] = "failed"
        result["errors"].append(str(exc))
        result["details"] = "Unable to execute pytest."

    return result
