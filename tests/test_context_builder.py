
from harness.context.builder import build_messages


def test_builder_includes_project_instructions():
    messages = build_messages("Explain the calculator implementation")

    system_content = messages[0].content

    assert "AI software engineering assistant" in system_content
    assert "Relevant source files" in system_content


def test_builder_includes_relevant_source_files():
    messages = build_messages("Explain the calculator implementation")

    system_content = messages[0].content

    assert "calculator.py" in system_content
    assert "def add" in system_content
    assert "def multiply" in system_content


def test_builder_includes_task():
    task = "Explain the calculator implementation"

    messages = build_messages(task)

    assert messages[1].content == task


def test_builder_handles_no_relevant_files():
    messages = build_messages("Explain the unrelated weather forecasting system")

    system_content = messages[0].content

    assert "No task-relevant source files were selected." in system_content
