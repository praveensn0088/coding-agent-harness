from langchain_core.messages import AIMessage

from harness.agent.state import AgentState
from harness.agent.config import MAX_AGENT_ITERATIONS


def route_after_agent(state: AgentState) -> str:
    """
    Decide whether the agent should execute tools or stop.
    """

    # Stop if the maximum number of agent iterations is reached.
    if state["iteration"] >= MAX_AGENT_ITERATIONS:
        return "end"

    messages = state["messages"]

    if not messages:
        return "end"

    last_message = messages[-1]

    # Continue to tools when the LLM requests tool execution.
    if isinstance(last_message, AIMessage) and last_message.tool_calls:
        return "tool_node"

    # Otherwise, the agent has produced its final response.
    return "end"