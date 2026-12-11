
from langchain_core.messages import HumanMessage, AIMessage

from harness.agent.state import AgentState


def test_agent_state_structure():

    state: AgentState = {
        "task": "Fix division by zero",
        "messages": [
            HumanMessage(content="Fix division by zero")
        ],
        "context": "calculator.py contains division logic",
        "skill": "Bug fixing workflow",
        "iteration": 0,
        "final_response": "",
    }

    assert state["task"] == "Fix division by zero"
    assert len(state["messages"]) == 1
    assert state["context"]
    assert state["skill"]
    assert state["iteration"] == 0
    assert state["final_response"] == ""
