
from harness.sensors.syntax import validate_python_syntax
from harness.sensors.static_analysis import run_static_analysis
from harness.sensors.test_execution import run_tests


def run_quality_gate(
    file_paths: list[str],
    test_path: str = "tests",
    timeout: int = 300,
) -> dict:
    """
    Run syntax, static analysis, and automated test checks.

    Returns one consolidated quality report.
    """

    result = {
        "sensor": "quality_gate",
        "status": "passed",
        "checks": {
            "syntax": [],
            "static_analysis": [],
            "tests": None,
        },
        "errors": [],
        "details": "",
    }

    # 1. Run syntax and static analysis for each modified file.
    for file_path in file_paths:
        syntax_result = validate_python_syntax(file_path)
        static_result = run_static_analysis(file_path)

        result["checks"]["syntax"].append({
            "file": file_path,
            "result": syntax_result,
        })

        result["checks"]["static_analysis"].append({
            "file": file_path,
            "result": static_result,
        })

        if syntax_result["status"] != "passed":
            result["errors"].extend(
                [
                    f"Syntax [{file_path}]: {error}"
                    for error in syntax_result["errors"]
                ]
            )

        if static_result["status"] != "passed":
            result["errors"].extend(
                [
                    f"Static analysis [{file_path}]: {error}"
                    for error in static_result["errors"]
                ]
            )

    # 2. Execute automated tests.
    test_result = run_tests(
        test_path=test_path,
        timeout=timeout,
    )

    result["checks"]["tests"] = test_result

    if test_result["status"] != "passed":
        result["errors"].extend(
            [
                f"Tests: {error}"
                for error in test_result["errors"]
            ]
        )

    # 3. Determine the overall quality gate result.
    if result["errors"]:
        result["status"] = "failed"
        result["details"] = (
            f"Quality gate failed with {len(result['errors'])} issue(s)."
        )
    else:
        result["details"] = (
            "All quality checks passed successfully."
        )

    return result
