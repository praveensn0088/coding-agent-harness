
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from harness.agent.node import create_agent_node
from unittest.mock import patch

from langchain_core.messages import HumanMessage, SystemMessage


class FakeLLM:
    def __init__(self):
        self.messages = None

    def invoke(self, messages):
        self.messages = messages
        
        return AIMessage(
            content="I will search the calculator source code."
        )


def test_agent_node_invokes_llm():

    fake_llm = FakeLLM()
    agent_node = create_agent_node(fake_llm)

    state = {
        "task": "Find the add function",
        "messages": [
            HumanMessage(content="Find the add function")
        ],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
    }

    result = agent_node(state)

    assert len(fake_llm.messages) == 2

    assert isinstance(
        fake_llm.messages[0],
        SystemMessage
    )

    assert isinstance(
        fake_llm.messages[1],
        HumanMessage
    )

    assert result["messages"][0].content == (
        "I will search the calculator source code."
    )

    assert result["iteration"] == 1


def test_agent_node_adds_task_when_messages_empty():

    fake_llm = FakeLLM()
    agent_node = create_agent_node(fake_llm)

    state = {
        "task": "Inspect calculator.py",
        "messages": [],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
    }

    result = agent_node(state)

    assert len(fake_llm.messages) == 2

    assert fake_llm.messages[1].content == (
        "Inspect calculator.py"
    )

    assert result["iteration"] == 1

def test_agent_node_includes_dynamic_context_and_skill():

    fake_messages = [
        SystemMessage(content="Dynamic source context: calculator.py"),
        HumanMessage(content="Fix the calculator bug"),
    ]

    fake_skill = "Investigate, fix, and validate the bug."

    fake_llm = FakeLLM()

    with patch(
        "harness.agent.node.build_messages",
        return_value=fake_messages.copy(),
    ) as mock_builder, patch(
        "harness.agent.node.load_skill",
        return_value=fake_skill,
    ) as mock_skill:

        agent_node = create_agent_node(fake_llm)

        state = {
            "task": "Fix the calculator bug",
            "messages": [],
            "context": "",
            "skill": "bug_fix",
            "iteration": 0,
            "final_response": "",
        }

        result = agent_node(state)

        system_content = fake_llm.messages[0].content

        assert "Dynamic source context: calculator.py" in system_content
        assert "Investigate, fix, and validate the bug." in system_content
        assert "You are a coding agent" in system_content

        mock_builder.assert_called_once_with("Fix the calculator bug")
        mock_skill.assert_called_once_with("bug_fix")

        assert result["iteration"] == 1