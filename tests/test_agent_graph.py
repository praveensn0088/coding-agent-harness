
from harness.agent.graph import create_agent_graph


class FakeLLM:
    """Fake LLM for graph construction testing."""

    def bind_tools(self, tools):
        self.tools = tools
        return self


def test_agent_graph_compiles():

    fake_llm = FakeLLM()

    graph = create_agent_graph(fake_llm)

    assert graph is not None
    assert len(fake_llm.tools) == 4


def test_agent_graph_has_expected_nodes():

    fake_llm = FakeLLM()

    graph = create_agent_graph(fake_llm)

    graph_nodes = set(graph.get_graph().nodes.keys())

    assert "agent" in graph_nodes
    assert "tool_node" in graph_nodes
    assert "__start__" in graph_nodes
    assert "__end__" in graph_nodes
