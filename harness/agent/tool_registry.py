
from harness.tools.filesystem import list_files
from harness.tools.search import search_code
from harness.tools.file_operations import write_file
from harness.tools.terminal import run_command


# Central registry of tools available to the coding agent.
TOOLS = [
    list_files,
    search_code,
    write_file,
    run_command,
]


def get_tools():
    """Return all tools registered with the coding agent."""
    return TOOLS


def bind_tools_to_llm(llm):
    """Bind registered tools to the configured LLM."""
    return llm.bind_tools(TOOLS)
