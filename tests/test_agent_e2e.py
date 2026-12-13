
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from harness.agent import quality_node as quality_node_module
from harness.agent.graph import create_agent_graph


class FakeLLM:
    def __init__(self):
        self.call_count = 0

    def bind_tools(self, tools):
        return self

    def invoke(self, messages):
        self.call_count += 1

        # First call: request a tool.
        if self.call_count == 1:
            return AIMessage(
                content="I will search the project.",
                tool_calls=[
                    {
                        "name": "search_code",
                        "args": {"query": "def add"},
                        "id": "call_001",
                        "type": "tool_call",
                    }
                ],
            )

        # Second call: return the final response.
        assert any(
            isinstance(message, ToolMessage)
            for message in messages
        )

        return AIMessage(
            content="I found the add function in the project."
        )


def test_agent_graph_executes_tool_and_returns_final_response(monkeypatch):
    fake_llm = FakeLLM()

    # Keep this test focused on tool execution.
    # Stage 7 quality behavior is tested separately.
    monkeypatch.setattr(
        quality_node_module,
        "run_quality_gate",
        lambda file_paths, test_path, timeout: {
            "sensor": "quality_gate",
            "status": "passed",
            "errors": [],
            "details": "All quality checks passed.",
        },
    )

    graph = create_agent_graph(fake_llm)

    initial_state = {
        "task": "Find the add function in the project",
        "messages": [
            HumanMessage(
                content="Find the add function in the project"
            )
        ],
        "context": "",
        "skill": "",
        "iteration": 0,
        "final_response": "",
        "files_to_validate": [
            "workspace/sample_app/calculator.py"
        ],
        "correction_attempts": 0,
    }

    result = graph.invoke(initial_state)

    assert fake_llm.call_count == 2
    assert result["quality_result"]["status"] == "passed"
    assert result["correction_attempts"] == 0
    assert isinstance(result["messages"][-1], AIMessage)
    assert "add function" in result["messages"][-1].content
