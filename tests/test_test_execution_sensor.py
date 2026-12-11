
from harness.sensors.test_execution import run_tests


def test_successful_test_execution():
    result = run_tests(
        "tests/fixtures/sample_tests",
        timeout=60,
    )

    assert result["sensor"] == "test_execution"
    assert result["status"] == "passed"
    assert result["return_code"] == 0
    assert result["details"] == "All automated tests passed."


def test_missing_test_path():
    result = run_tests("tests/nonexistent_folder")

    assert result["status"] == "failed"
    assert "not found" in result["errors"][0].lower()


def test_reject_path_outside_workspace():
    result = run_tests("../outside")

    assert result["status"] == "failed"
    assert "outside" in result["errors"][0].lower()
