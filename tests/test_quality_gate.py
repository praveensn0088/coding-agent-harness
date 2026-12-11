
from harness.sensors.quality_gate import run_quality_gate


def passing_result(sensor):
    return {
        "sensor": sensor,
        "status": "passed",
        "errors": [],
        "details": "Check passed.",
    }


def failing_result(sensor):
    return {
        "sensor": sensor,
        "status": "failed",
        "errors": ["Sample failure"],
        "details": "Check failed.",
    }


def test_quality_gate_passes_when_all_checks_pass(monkeypatch):
    monkeypatch.setattr(
        "harness.sensors.quality_gate.validate_python_syntax",
        lambda path: passing_result("syntax"),
    )
    monkeypatch.setattr(
        "harness.sensors.quality_gate.run_static_analysis",
        lambda path: passing_result("static_analysis"),
    )
    monkeypatch.setattr(
        "harness.sensors.quality_gate.run_tests",
        lambda test_path, timeout: passing_result("test_execution"),
    )

    result = run_quality_gate(["sample.py"])

    assert result["sensor"] == "quality_gate"
    assert result["status"] == "passed"
    assert result["errors"] == []
    assert result["checks"]["tests"]["status"] == "passed"


def test_quality_gate_fails_when_syntax_fails(monkeypatch):
    monkeypatch.setattr(
        "harness.sensors.quality_gate.validate_python_syntax",
        lambda path: failing_result("syntax"),
    )
    monkeypatch.setattr(
        "harness.sensors.quality_gate.run_static_analysis",
        lambda path: passing_result("static_analysis"),
    )
    monkeypatch.setattr(
        "harness.sensors.quality_gate.run_tests",
        lambda test_path, timeout: passing_result("test_execution"),
    )

    result = run_quality_gate(["sample.py"])

    assert result["status"] == "failed"
    assert any("Syntax" in error for error in result["errors"])


def test_quality_gate_fails_when_static_analysis_fails(monkeypatch):
    monkeypatch.setattr(
        "harness.sensors.quality_gate.validate_python_syntax",
        lambda path: passing_result("syntax"),
    )
    monkeypatch.setattr(
        "harness.sensors.quality_gate.run_static_analysis",
        lambda path: failing_result("static_analysis"),
    )
    monkeypatch.setattr(
        "harness.sensors.quality_gate.run_tests",
        lambda test_path, timeout: passing_result("test_execution"),
    )

    result = run_quality_gate(["sample.py"])

    assert result["status"] == "failed"
    assert any(
        "Static analysis" in error
        for error in result["errors"]
    )


def test_quality_gate_fails_when_tests_fail(monkeypatch):
    monkeypatch.setattr(
        "harness.sensors.quality_gate.validate_python_syntax",
        lambda path: passing_result("syntax"),
    )
    monkeypatch.setattr(
        "harness.sensors.quality_gate.run_static_analysis",
        lambda path: passing_result("static_analysis"),
    )
    monkeypatch.setattr(
        "harness.sensors.quality_gate.run_tests",
        lambda test_path, timeout: failing_result("test_execution"),
    )

    result = run_quality_gate(["sample.py"])

    assert result["status"] == "failed"
    assert any("Tests" in error for error in result["errors"])
    