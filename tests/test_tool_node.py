
from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode
from langgraph.runtime import Runtime

from harness.agent.tool_node import create_tool_node


@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b


def test_tool_node_executes_tool():

    tool_node = ToolNode([add_numbers])

    state = {
        "messages": [
            AIMessage(
                content="",
                tool_calls=[
                    {
                        "name": "add_numbers",
                        "args": {
                            "a": 10,
                            "b": 20
                        },
                        "id": "call_123",
                        "type": "tool_call",
                    }
                ],
            )
        ]
    }

    result = tool_node.invoke(state, runtime=Runtime())

    tool_messages = result["messages"]

    assert len(tool_messages) == 1
    assert tool_messages[0].content == "30"
    assert tool_messages[0].name == "add_numbers"


def test_tool_node_executes_tool():

    tool_node = ToolNode([add_numbers])

    state = {
        "messages": [
            AIMessage(
                content="",
                tool_calls=[
                    {
                        "name": "add_numbers",
                        "args": {"a": 10, "b": 20},
                        "id": "call_123",
                        "type": "tool_call",
                    }
                ],
            )
        ]
    }

    # Provide Runtime explicitly for standalone ToolNode testing.
    result = tool_node.invoke(state, runtime=Runtime())

    tool_messages = result["messages"]

    assert len(tool_messages) == 1
    assert tool_messages[0].content == "30"
    assert tool_messages[0].name == "add_numbers"
