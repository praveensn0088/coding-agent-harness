
import json
import subprocess
import sys
from pathlib import Path


def run_static_analysis(file_path: str) -> dict:
    """
    Run Ruff static analysis against a Python file.
    """

    path = Path(file_path).resolve()

    result = {
        "sensor": "static_analysis",
        "status": "passed",
        "errors": [],
        "details": "",
    }

    if not path.exists():
        result["status"] = "failed"
        result["errors"].append(f"File not found: {file_path}")
        result["details"] = "Static analysis could not run."
        return result

    if not path.is_file() or path.suffix != ".py":
        result["status"] = "failed"
        result["errors"].append("A Python file is required.")
        result["details"] = "Unsupported file."
        return result

    try:
        completed = subprocess.run(
            [
                sys.executable,
                "-m",
                "ruff",
                "check",
                "--output-format",
                "json",
                str(path),
            ],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )

        if completed.returncode == 0:
            result["details"] = "Ruff static analysis successful."
            return result

        if completed.returncode == 1:
            diagnostics = json.loads(completed.stdout)

            result["status"] = "failed"
            result["errors"] = [
                (
                    f"Line {item.get('location', {}).get('row')}: "
                    f"{item.get('code')} - {item.get('message')}"
                )
                for item in diagnostics
            ]
            result["details"] = (
                f"Ruff detected {len(diagnostics)} issue(s)."
            )
            return result

        result["status"] = "failed"
        result["errors"].append(
            completed.stderr.strip()
            or f"Ruff exited with code {completed.returncode}."
        )
        result["details"] = "Ruff execution failed."

    except subprocess.TimeoutExpired:
        result["status"] = "failed"
        result["errors"].append("Ruff execution timed out.")
        result["details"] = "Static analysis timed out."

    except (OSError, json.JSONDecodeError) as exc:
        result["status"] = "failed"
        result["errors"].append(str(exc))
        result["details"] = "Unable to complete static analysis."

    return result
