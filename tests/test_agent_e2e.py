
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from harness.agent.graph import create_agent_graph


class FakeLLM:
    """Simulates an LLM that first requests a tool, then responds."""

    def __init__(self):
        self.call_count = 0

    def bind_tools(self, tools):
        self.tools = tools
        return self

    def invoke(self, messages):
        self.call_count += 1

        if self.call_count == 1:
            return AIMessage(
                content="",
                tool_calls=[
                    {
                        "name": "search_code",
                        "args": {"query": "def add"},
                        "id": "call_001",
                        "type": "tool_call",
                    }
                ],
            )

        tool_results = [
            message
            for message in messages
            if isinstance(message, ToolMessage)
        ]

        assert tool_results, "Expected a tool result before final response."

        return AIMessage(
            content="I searched the project and inspected the matching code.",
        )


def test_agent_graph_executes_tool_and_returns_final_response():

    fake_llm = FakeLLM()
    graph = create_agent_graph(fake_llm)

    initial_state = {
        "task": "Find the add function in the project",
        "messages": [HumanMessage(content="Find the add function in the project")],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
    }

    result = graph.invoke(initial_state)

    assert fake_llm.call_count == 2

    assert any(
        isinstance(message, ToolMessage)
        for message in result["messages"]
    )

    assert result["messages"][-1].content == (
        "I searched the project and inspected the matching code."
    )

    assert result["iteration"] == 2
