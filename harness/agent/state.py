from typing import Annotated, TypedDict
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    task: str
    messages: Annotated[list[AnyMessage], add_messages]
    context: str
    skill: str
    iteration: int
    final_response: str