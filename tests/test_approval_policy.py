
from harness.agent.approval import (
    requires_approval,
    get_approval_requests,
)


def test_write_file_requires_approval():
    assert requires_approval("write_file") is True


def test_run_command_requires_approval():
    assert requires_approval("run_command") is True


def test_list_files_does_not_require_approval():
    assert requires_approval("list_files") is False


def test_search_code_does_not_require_approval():
    assert requires_approval("search_code") is False


def test_get_approval_requests_filters_sensitive_tools():
    tool_calls = [
        {
            "id": "call_001",
            "name": "search_code",
            "args": {"query": "def add"},
        },
        {
            "id": "call_002",
            "name": "write_file",
            "args": {
                "file_path": "calculator.py",
                "content": "def add(a, b): return a + b",
            },
        },
        {
            "id": "call_003",
            "name": "run_command",
            "args": {"command": "python -m pytest"},
        },
    ]

    requests = get_approval_requests(tool_calls)

    assert len(requests) == 2
    assert requests[0]["name"] == "write_file"
    assert requests[1]["name"] == "run_command"


def test_get_approval_requests_returns_empty_for_read_only_tools():
    tool_calls = [
        {
            "id": "call_001",
            "name": "list_files",
            "args": {"directory": "."},
        },
        {
            "id": "call_002",
            "name": "search_code",
            "args": {"query": "def add"},
        },
    ]

    assert get_approval_requests(tool_calls) == []
