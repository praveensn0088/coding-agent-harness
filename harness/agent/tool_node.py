
from langgraph.prebuilt import ToolNode

from harness.agent.tool_registry import get_tools


def create_tool_node() -> ToolNode:
    """
    Create a LangGraph ToolNode using registered harness tools.
    """
    tools = get_tools()

    return ToolNode(tools)
