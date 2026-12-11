
from typing import Callable

from langchain_core.messages import HumanMessage, SystemMessage

from harness.agent.state import AgentState
from harness.context.builder import build_messages
from harness.skills.loader import load_skill


SYSTEM_PROMPT = """
You are a coding agent working inside a controlled software workspace.

Your responsibilities:
1. Understand the user's software engineering task.
2. Inspect relevant source code before making changes.
3. Use available tools when additional information or actions are required.
4. Follow project instructions and architecture.
5. Follow the loaded skill when one is provided.
6. Never claim an operation succeeded unless a tool confirms it.
7. Provide a concise summary when the task is complete.

Use registered tools when appropriate.
"""


def create_agent_node(llm) -> Callable:

    def agent_node(state: AgentState) -> dict:

        task = state["task"]

        # Build project instructions and task-relevant source context.
        context_messages = build_messages(task)
        existing_system_prompt = context_messages[0].content

        # Load the task-specific skill.
        skill_name = state.get("skill", "").strip()

        skill_content = ""
        if skill_name:
            skill_content = load_skill(skill_name)

        # Combine all system-level instructions.
        enhanced_system_prompt = f"""
{SYSTEM_PROMPT}

{existing_system_prompt}

TASK-SPECIFIC SKILL:
{skill_content if skill_content else "No additional skill loaded."}
"""

        system_message = SystemMessage(
            content=enhanced_system_prompt
        )

        # Preserve the conversation maintained by LangGraph.
        conversation_messages = state["messages"]

        if not conversation_messages:
            conversation_messages = [
                HumanMessage(content=task)
            ]

        # Send system context and complete conversation to the LLM.
        prompt_messages = [
            system_message,
            *conversation_messages,
        ]

        response = llm.invoke(prompt_messages)

        return {
            "messages": [response],
            "iteration": state["iteration"] + 1,
        }

    return agent_node
