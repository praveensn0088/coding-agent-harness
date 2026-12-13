
from typing import Annotated, TypedDict, NotRequired

from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    # Original task and conversation
    task: str
    messages: Annotated[list[AnyMessage], add_messages]

    # Project context and skill
    context: str
    skill: str

    # Agent execution tracking
    iteration: int
    final_response: str

    # Quality gate information
    files_to_validate: NotRequired[list[str]]
    quality_result: NotRequired[dict]
    quality_feedback: NotRequired[str]

    # Self-correction tracking
    correction_attempts: NotRequired[int]
