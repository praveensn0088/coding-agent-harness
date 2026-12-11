
import ast
from pathlib import Path


def validate_python_syntax(file_path: str) -> dict:
    """
    Validate Python syntax using Python's AST parser.
    """

    path = Path(file_path)

    result = {
        "sensor": "syntax",
        "status": "passed",
        "errors": [],
        "details": "",
    }

    if not path.exists():
        result["status"] = "failed"
        result["errors"].append(f"File not found: {file_path}")
        result["details"] = "Syntax validation could not run."
        return result

    if not path.is_file():
        result["status"] = "failed"
        result["errors"].append(f"Not a file: {file_path}")
        result["details"] = "Syntax validation could not run."
        return result

    if path.suffix != ".py":
        result["status"] = "failed"
        result["errors"].append("Only Python files are supported.")
        result["details"] = "Unsupported file type."
        return result

    try:
        source_code = path.read_text(encoding="utf-8")
        ast.parse(source_code, filename=str(path))

        result["details"] = "Python syntax validation successful."

    except SyntaxError as exc:
        result["status"] = "failed"

        error_message = (
            f"Line {exc.lineno}, column {exc.offset}: {exc.msg}"
        )

        result["errors"].append(error_message)
        result["details"] = "Python syntax validation failed."

    except (OSError, UnicodeError) as exc:
        result["status"] = "failed"
        result["errors"].append(str(exc))
        result["details"] = "Unable to read the Python file."

    return result
