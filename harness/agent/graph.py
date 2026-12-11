
from langgraph.graph import StateGraph, START, END

from harness.agent.state import AgentState
from harness.agent.node import create_agent_node
from harness.agent.tool_node import create_tool_node
from harness.agent.tool_registry import bind_tools_to_llm
from harness.agent.routing import route_after_agent


def create_agent_graph(llm):
    """
    Build and compile the Coding Agent LangGraph workflow.
    """

    # 1. Bind registered tools to the LLM.
    llm_with_tools = bind_tools_to_llm(llm)

    # 2. Create graph nodes.
    agent_node = create_agent_node(llm_with_tools)
    tool_node = create_tool_node()

    # 3. Initialize graph with shared state.
    builder = StateGraph(AgentState)

    # 4. Register nodes.
    builder.add_node("agent", agent_node)
    builder.add_node("tool_node", tool_node)

    # 5. Define workflow entry point.
    builder.add_edge(START, "agent")

    # 6. Route based on the LLM response.
    builder.add_conditional_edges(
        "agent",
        route_after_agent,
        {
            "tool_node": "tool_node",
            "end": END,
        },
    )

    # 7. Return tool results to the agent.
    builder.add_edge("tool_node", "agent")

    # 8. Compile the graph.
    return builder.compile()
