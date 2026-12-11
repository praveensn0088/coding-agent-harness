from langchain_core.messages import AIMessage

from harness.agent.routing import route_after_agent
from harness.agent.config import MAX_AGENT_ITERATIONS


def test_route_to_tool_node_when_tool_call_exists():
    state = {
        "task": "Find the add function",
        "messages": [
            AIMessage(
                content="",
                tool_calls=[
                    {
                        "name": "search_code",
                        "args": {"query": "def add"},
                        "id": "call_123",
                        "type": "tool_call",
                    }
                ],
            )
        ],
        "context": "",
        "skill": "",
        "iteration": 1,
        "final_response": "",
    }

    assert route_after_agent(state) == "tool_node"


def test_route_to_end_when_no_tool_call():
    state = {
        "task": "Explain the project",
        "messages": [AIMessage(content="This is the project explanation.")],
        "context": "",
        "skill": "",
        "iteration": 1,
        "final_response": "",
    }

    assert route_after_agent(state) == "end"


def test_route_to_end_when_iteration_limit_reached():
    state = {
        "task": "Investigate the project",
        "messages": [
            AIMessage(
                content="",
                tool_calls=[
                    {
                        "name": "search_code",
                        "args": {"query": "def add"},
                        "id": "call_456",
                        "type": "tool_call",
                    }
                ],
            )
        ],
        "context": "",
        "skill": "",
        "iteration": MAX_AGENT_ITERATIONS,
        "final_response": "",
    }

    assert route_after_agent(state) == "end"


def test_route_to_end_when_messages_are_empty():
    state = {
        "task": "Investigate the project",
        "messages": [],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
    }

    assert route_after_agent(state) == "end"