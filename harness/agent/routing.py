
from langchain_core.messages import AIMessage

from harness.agent.state import AgentState
from harness.agent.config import (
    MAX_AGENT_ITERATIONS,
    MAX_CORRECTION_ATTEMPTS,
)


def route_after_agent(state: AgentState) -> str:
    """
    Decide whether to execute tools or evaluate quality.
    """

    if state["iteration"] >= MAX_AGENT_ITERATIONS:
        return "quality_node"

    messages = state["messages"]

    if not messages:
        return "quality_node"

    last_message = messages[-1]

    if isinstance(last_message, AIMessage) and last_message.tool_calls:
        return "tool_node"

    return "quality_node"


def route_after_quality(state: AgentState) -> str:
    """
    Decide whether to finish or attempt self-correction.
    """

    quality_result = state.get("quality_result", {})

    # Successful quality evaluation ends the workflow.
    if quality_result.get("status") == "passed":
        return "end"

    # Stop if the maximum correction attempts are reached.
    correction_attempts = state.get("correction_attempts", 0)

    if correction_attempts >= MAX_CORRECTION_ATTEMPTS:
        return "end"

    return "correction_node"
