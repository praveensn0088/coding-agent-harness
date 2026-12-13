
from langchain_core.messages import AIMessage

from harness.agent.graph import create_agent_graph


class FakeLLM:
    """Minimal fake LLM for graph construction tests."""

    def bind_tools(self, tools):
        return self

    def invoke(self, messages):
        return AIMessage(content="Implementation completed.")


def test_agent_graph_compiles():
    fake_llm = FakeLLM()

    graph = create_agent_graph(fake_llm)

    assert graph is not None


def test_agent_graph_contains_all_nodes():
    fake_llm = FakeLLM()

    graph = create_agent_graph(fake_llm)

    expected_nodes = {
        "agent",
        "tool_node",
        "quality_node",
        "correction_node",
    }

    actual_nodes = set(graph.nodes.keys()) - {"__start__"}

    assert actual_nodes == expected_nodes


def test_agent_graph_has_quality_and_correction_nodes():
    fake_llm = FakeLLM()

    graph = create_agent_graph(fake_llm)

    assert "quality_node" in graph.nodes
    assert "correction_node" in graph.nodes


def test_agent_graph_has_agent_and_tool_nodes():
    fake_llm = FakeLLM()

    graph = create_agent_graph(fake_llm)

    assert "agent" in graph.nodes
    assert "tool_node" in graph.nodes
