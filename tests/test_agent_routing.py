
from langchain_core.messages import AIMessage

from harness.agent.routing import (
    route_after_agent,
    route_after_quality,
)
from harness.agent.config import (
    MAX_AGENT_ITERATIONS,
    MAX_CORRECTION_ATTEMPTS,
)


def create_state(
    messages=None,
    iteration=0,
    quality_result=None,
    correction_attempts=0,
):
    """Create a reusable AgentState test fixture."""

    state = {
        "task": "Fix calculator addition",
        "messages": messages or [],
        "context": "",
        "skill": "",
        "iteration": iteration,
        "final_response": "",
        "correction_attempts": correction_attempts,
    }

    if quality_result is not None:
        state["quality_result"] = quality_result

    return state


def test_route_to_tool_node_when_tool_call_exists():
    message = AIMessage(
        content="Inspect source code.",
        tool_calls=[
            {
                "name": "search_code",
                "args": {"query": "def add"},
                "id": "call_001",
                "type": "tool_call",
            }
        ],
    )

    state = create_state(messages=[message])

    assert route_after_agent(state) == "tool_node"


def test_route_to_quality_node_when_no_tool_call():
    message = AIMessage(content="Implementation completed.")

    state = create_state(messages=[message])

    assert route_after_agent(state) == "quality_node"


def test_route_to_quality_node_when_max_iterations_reached():
    state = create_state(
        iteration=MAX_AGENT_ITERATIONS,
    )

    assert route_after_agent(state) == "quality_node"


def test_route_to_quality_node_when_messages_are_empty():
    state = create_state(messages=[])

    assert route_after_agent(state) == "quality_node"


def test_quality_passed_routes_to_end():
    state = create_state(
        quality_result={"status": "passed"}
    )

    assert route_after_quality(state) == "end"


def test_quality_failed_routes_to_correction():
    state = create_state(
        quality_result={"status": "failed"}
    )

    assert route_after_quality(state) == "correction_node"


def test_missing_quality_result_routes_to_correction():
    state = create_state()

    assert route_after_quality(state) == "correction_node"


def test_quality_failed_routes_to_end_after_max_corrections():
    state = create_state(
        quality_result={"status": "failed"},
        correction_attempts=MAX_CORRECTION_ATTEMPTS,
    )

    assert route_after_quality(state) == "end"


def test_quality_failed_allows_correction_below_limit():
    state = create_state(
        quality_result={"status": "failed"},
        correction_attempts=MAX_CORRECTION_ATTEMPTS - 1,
    )

    assert route_after_quality(state) == "correction_node"
