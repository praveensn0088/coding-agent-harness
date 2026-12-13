
from langgraph.graph import StateGraph, START, END

from harness.agent.state import AgentState
from harness.agent.node import create_agent_node
from harness.agent.tool_node import create_tool_node
from harness.agent.tool_registry import bind_tools_to_llm
from harness.agent.routing import (
    route_after_agent,
    route_after_quality,
)
from harness.agent.quality_node import create_quality_node
from harness.agent.correction_node import create_correction_node


def create_agent_graph(llm):
    # Bind existing tools to the LLM.
    llm_with_tools = bind_tools_to_llm(llm)

    # Create graph nodes.
    agent_node = create_agent_node(llm_with_tools)
    tool_node = create_tool_node()
    quality_node = create_quality_node()
    correction_node = create_correction_node(llm_with_tools)

    # Initialize graph.
    builder = StateGraph(AgentState)

    builder.add_node("agent", agent_node)
    builder.add_node("tool_node", tool_node)
    builder.add_node("quality_node", quality_node)
    builder.add_node("correction_node", correction_node)

    # Starting point.
    builder.add_edge(START, "agent")

    # Agent routing.
    builder.add_conditional_edges(
        "agent",
        route_after_agent,
        {
            "tool_node": "tool_node",
            "quality_node": "quality_node",
        },
    )

    # Tool execution returns to agent.
    builder.add_edge("tool_node", "agent")

    # Quality evaluation routing.
    builder.add_conditional_edges(
        "quality_node",
        route_after_quality,
        {
            "end": END,
            "correction_node": "correction_node",
        },
    )

    # Self-correction returns to agent.
    builder.add_edge("correction_node", "agent")

    return builder.compile()
