
from langchain_core.messages import AIMessage, SystemMessage

from harness.agent import node as agent_node_module
from harness.agent import quality_node as quality_node_module
from harness.agent.config import MAX_CORRECTION_ATTEMPTS
from harness.agent.graph import create_agent_graph


class FakeLLM:
    """Fake LLM that returns a response without calling an external API."""

    def __init__(self):
        self.invoke_count = 0

    def bind_tools(self, tools):
        return self

    def invoke(self, messages):
        self.invoke_count += 1
        return AIMessage(
            content=f"Fake agent response {self.invoke_count}"
        )


def create_initial_state():
    return {
        "task": "Fix calculator addition",
        "messages": [],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
        "files_to_validate": [
            "workspace/sample_app/calculator.py"
        ],
        "correction_attempts": 0,
    }


def test_agent_recovers_after_quality_failure(monkeypatch):
    fake_llm = FakeLLM()
    quality_call_count = 0

    # Avoid loading actual project context.
    monkeypatch.setattr(
        agent_node_module,
        "build_messages",
        lambda task: [
            SystemMessage(content="Test project context")
        ],
    )

    # First quality check fails; second passes.
    def fake_quality_gate(file_paths, test_path, timeout):
        nonlocal quality_call_count
        quality_call_count += 1

        if quality_call_count == 1:
            return {
                "sensor": "quality_gate",
                "status": "failed",
                "errors": ["F821: Undefined name 'total'"],
                "details": "Quality checks failed.",
            }

        return {
            "sensor": "quality_gate",
            "status": "passed",
            "errors": [],
            "details": "All quality checks passed.",
        }

    monkeypatch.setattr(
        quality_node_module,
        "run_quality_gate",
        fake_quality_gate,
    )

    graph = create_agent_graph(fake_llm)
    result = graph.invoke(create_initial_state())

    assert result["quality_result"]["status"] == "passed"
    assert result["correction_attempts"] == 1
    assert result["iteration"] == 2
    assert quality_call_count == 2

    # Agent → Correction → Agent
    assert fake_llm.invoke_count == 3


def test_agent_stops_after_max_correction_attempts(monkeypatch):
    fake_llm = FakeLLM()
    quality_call_count = 0

    monkeypatch.setattr(
        agent_node_module,
        "build_messages",
        lambda task: [
            SystemMessage(content="Test project context")
        ],
    )

    # Simulate a quality gate that always fails.
    def fake_quality_gate(file_paths, test_path, timeout):
        nonlocal quality_call_count
        quality_call_count += 1

        return {
            "sensor": "quality_gate",
            "status": "failed",
            "errors": ["Simulated persistent quality failure."],
            "details": "Quality checks failed.",
        }

    monkeypatch.setattr(
        quality_node_module,
        "run_quality_gate",
        fake_quality_gate,
    )

    graph = create_agent_graph(fake_llm)
    result = graph.invoke(create_initial_state())

    assert result["quality_result"]["status"] == "failed"
    assert result["correction_attempts"] == MAX_CORRECTION_ATTEMPTS

    # One initial quality check plus one after each correction.
    assert quality_call_count == MAX_CORRECTION_ATTEMPTS + 1
