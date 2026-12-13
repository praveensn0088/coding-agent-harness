
from langchain_core.messages import AIMessage, HumanMessage

from harness.agent.correction_node import create_correction_node


class FakeLLM:
    def __init__(self):
        self.messages = None

    def invoke(self, messages):
        self.messages = messages
        return AIMessage(content="I corrected the implementation.")


def test_correction_node_returns_llm_response():
    fake_llm = FakeLLM()
    node = create_correction_node(fake_llm)

    state = {
        "task": "Fix calculator addition",
        "messages": [
            HumanMessage(content="Fix the addition function.")
        ],
        "context": "",
        "skill": "",
        "iteration": 1,
        "final_response": "",
        "quality_feedback": "Test failed: expected 5 but received 4.",
        "correction_attempts": 0,
    }

    result = node(state)

    assert result["messages"][0].content == (
        "I corrected the implementation."
    )
    assert result["correction_attempts"] == 1
    assert result["quality_feedback"] == (
        "Test failed: expected 5 but received 4."
    )


def test_correction_node_preserves_previous_conversation():
    fake_llm = FakeLLM()
    node = create_correction_node(fake_llm)

    original_message = HumanMessage(
        content="Please fix calculator.py."
    )

    state = {
        "task": "Fix calculator",
        "messages": [original_message],
        "context": "",
        "skill": "",
        "iteration": 1,
        "final_response": "",
        "quality_feedback": "Syntax error on line 10.",
        "correction_attempts": 1,
    }

    node(state)

    assert fake_llm.messages[1] is original_message
    assert "Syntax error on line 10." in (
        fake_llm.messages[-1].content
    )


def test_correction_node_increments_attempt_count():
    fake_llm = FakeLLM()
    node = create_correction_node(fake_llm)

    state = {
        "task": "Fix calculator",
        "messages": [],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
        "quality_feedback": "Ruff detected an unused import.",
        "correction_attempts": 2,
    }

    result = node(state)

    assert result["correction_attempts"] == 3
