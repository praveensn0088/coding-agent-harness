
from typing import Callable

from langchain_core.messages import HumanMessage, SystemMessage

from harness.agent.state import AgentState


CORRECTION_PROMPT = """
You are a self-correction agent in a controlled coding environment.

Your responsibility is to fix implementation problems identified by
the automated quality gate.

Follow this process:

1. Understand the original user task.
2. Analyze the quality gate feedback carefully.
3. Inspect relevant source files using available tools.
4. Identify the root cause of each failure.
5. Implement the smallest appropriate correction.
6. Do not make unrelated changes.
7. Do not claim that tests passed unless the quality gate confirms it.
8. Explain what you corrected.

Use the registered tools when necessary.

If the feedback indicates a test failure, investigate the failing
behavior instead of blindly changing the test.
"""


def create_correction_node(llm) -> Callable:
    """
    Create a LangGraph node responsible for self-correction.
    """

    def correction_node(state: AgentState) -> dict:
        task = state["task"]

        feedback = state.get(
            "quality_feedback",
            "No quality feedback available.",
        )

        correction_attempts = state.get("correction_attempts", 0)

        system_message = SystemMessage(
            content=CORRECTION_PROMPT
        )

        correction_request = HumanMessage(
            content=f"""
ORIGINAL USER TASK:
{task}

QUALITY GATE FEEDBACK:
{feedback}

CORRECTION ATTEMPT:
{correction_attempts + 1}

Please analyze the failures and correct the implementation.
"""
        )

        # Preserve the existing conversation history.
        conversation_messages = state.get("messages", [])

        prompt_messages = [
            system_message,
            *conversation_messages,
            correction_request,
        ]

        response = llm.invoke(prompt_messages)

        return {
            "messages": [response],
            "correction_attempts": correction_attempts + 1,
            "quality_feedback": feedback,
        }

    return correction_node
