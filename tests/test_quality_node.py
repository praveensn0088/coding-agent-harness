
from harness.agent.quality_node import create_quality_node


def test_quality_node_passes(monkeypatch):
    def fake_quality_gate(file_paths, test_path, timeout):
        return {
            "sensor": "quality_gate",
            "status": "passed",
            "errors": [],
            "details": "All checks passed.",
        }

    monkeypatch.setattr(
        "harness.agent.quality_node.run_quality_gate",
        fake_quality_gate,
    )

    node = create_quality_node()

    state = {
        "task": "Fix calculator",
        "messages": [],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
        "files_to_validate": ["calculator.py"],
    }

    result = node(state)

    assert result["quality_result"]["status"] == "passed"
    assert result["quality_feedback"] == "All quality checks passed."


def test_quality_node_returns_failure_feedback(monkeypatch):
    def fake_quality_gate(file_paths, test_path, timeout):
        return {
            "sensor": "quality_gate",
            "status": "failed",
            "errors": ["Syntax error on line 5"],
            "details": "Quality gate failed.",
        }

    monkeypatch.setattr(
        "harness.agent.quality_node.run_quality_gate",
        fake_quality_gate,
    )

    node = create_quality_node()

    state = {
        "task": "Fix calculator",
        "messages": [],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
        "files_to_validate": ["calculator.py"],
    }

    result = node(state)

    assert result["quality_result"]["status"] == "failed"
    assert "Syntax error on line 5" in result["quality_feedback"]


def test_quality_node_handles_missing_files():
    node = create_quality_node()

    state = {
        "task": "Fix calculator",
        "messages": [],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
    }

    result = node(state)

    assert result["quality_result"]["status"] == "failed"
    assert "No modified files" in result["quality_feedback"]
