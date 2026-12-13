
from typing import Callable

from harness.agent.state import AgentState
from harness.sensors.quality_gate import run_quality_gate


def create_quality_node() -> Callable:
    """
    Create a LangGraph node that evaluates code quality.
    """

    def quality_node(state: AgentState) -> dict:
        files_to_validate = state.get("files_to_validate", [])
        
        if not files_to_validate:
            return {
                "quality_result": {
                    "sensor": "quality_gate",
                    "status": "failed",
                    "errors": ["No modified files were provided for validation."],
                    "details": "Quality evaluation could not run.",
                },
                "quality_feedback": (
                    "No modified files were provided. "
                    "Identify the Python files changed by your implementation."
                ),
            }

        # Execute the consolidated quality gate.
        quality_result = run_quality_gate(
            file_paths=files_to_validate,
            test_path="tests",
            timeout=300,
        )

        # Convert quality errors into feedback for the agent.
        feedback = ""

        if quality_result["status"] == "failed":
            feedback = "\n".join(
                quality_result.get("errors", [])
            )
        else:
            feedback = "All quality checks passed."

        return {
            "quality_result": quality_result,
            "quality_feedback": feedback,
        }

    return quality_node
