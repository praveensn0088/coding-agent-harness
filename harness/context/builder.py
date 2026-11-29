from langchain_core.messages import HumanMessage, SystemMessage

from harness.context.loader import load_project_context
from harness.context.discovery import discover_project_files
from harness.context.selector import select_relevant_files
from harness.context.reader import read_selected_files


def build_messages(task: str) -> list:
    """Build task-aware LLM messages using selected project context."""

    # 1. Load core instructions and architecture.
    core_context = load_project_context()

    # 2. Discover eligible files.
    discovered_files = discover_project_files()

    # 3. Rank files according to the task.
    selected_files = select_relevant_files(
        task=task,
        files=discovered_files,
    )

    # 4. Safely read files under the context budget.
    file_context = read_selected_files(selected_files)

    # 5. Format the selected source code.
    source_context = "\n\n".join(
        f"### File: {file_path}\n\n```python\n{content}\n```"
        for file_path, content in file_context.items()
    )

    if not source_context:
        source_context = "No task-relevant source files were selected."

    # 6. Build the system prompt.
    system_prompt = f"""
        You are an AI software engineering assistant.

        Follow these project instructions:

        {core_context["instructions"]}

        Project architecture:

        {core_context["architecture"]}

        Relevant source files selected for this task:

        {source_context}

        Guidelines:
        - Use the provided source code as the primary reference for implementation.
        - Do not assume files or functionality exist unless supported by the context.
        - Follow the project instructions and architecture.
        - If context is insufficient, explicitly mention what is missing.
"""

    # 7. Return messages for the LLM.
    return [
        SystemMessage(content=system_prompt),
        HumanMessage(content=task),
    ]