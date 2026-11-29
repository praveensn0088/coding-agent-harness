
from harness.context.discovery import discover_project_files


def test_discover_project_files():
    files = discover_project_files()

    file_names = {file.name for file in files}

    assert "calculator.py" in file_names
    assert "test_calculator.py" in file_names
