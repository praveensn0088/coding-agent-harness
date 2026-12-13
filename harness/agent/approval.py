
APPROVAL_REQUIRED_TOOLS = frozenset({
    "write_file",
    "run_command",
})


def requires_approval(tool_name: str) -> bool:
    """Return whether a tool requires human authorization."""
    return tool_name in APPROVAL_REQUIRED_TOOLS


def get_approval_requests(tool_calls: list[dict]) -> list[dict]:
    """Return only tool calls that require human approval."""
    requests = []

    for tool_call in tool_calls:
        tool_name = tool_call.get("name", "")

        if requires_approval(tool_name):
            requests.append({
                "id": tool_call.get("id"),
                "name": tool_name,
                "args": tool_call.get("args", {}),
            })

    return requests
