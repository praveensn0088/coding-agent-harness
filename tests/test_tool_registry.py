
from harness.agent.tool_registry import get_tools, bind_tools_to_llm


def test_tool_registry_contains_expected_tools():

    tools = get_tools()

    tool_names = {tool.name for tool in tools}

    expected_tools = {
        "list_files",
        "search_code",
        "write_file",
        "run_command",
    }

    assert tool_names == expected_tools


def test_registered_tools_have_descriptions():

    tools = get_tools()

    for tool in tools:
        assert tool.description
        assert tool.args_schema is not None


def test_bind_tools_to_llm():

    class FakeLLM:
        def bind_tools(self, tools):
            self.bound_tools = tools
            return self

    fake_llm = FakeLLM()

    bound_llm = bind_tools_to_llm(fake_llm)

    assert bound_llm is fake_llm
    assert len(bound_llm.bound_tools) == 4
