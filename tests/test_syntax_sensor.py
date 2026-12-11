
from harness.sensors.syntax import validate_python_syntax


def test_valid_python_file(tmp_path):
    file_path = tmp_path / "valid.py"
    file_path.write_text(
        "def add(a, b):\n    return a + b\n",
        encoding="utf-8",
    )

    result = validate_python_syntax(str(file_path))

    assert result["sensor"] == "syntax"
    assert result["status"] == "passed"
    assert result["errors"] == []


def test_invalid_python_file(tmp_path):
    file_path = tmp_path / "invalid.py"
    file_path.write_text(
        "def add(a, b)\n    return a + b\n",
        encoding="utf-8",
    )

    result = validate_python_syntax(str(file_path))

    assert result["status"] == "failed"
    assert len(result["errors"]) == 1
    assert "Line 1" in result["errors"][0]


def test_missing_file(tmp_path):
    file_path = tmp_path / "missing.py"

    result = validate_python_syntax(str(file_path))

    assert result["status"] == "failed"
    assert "File not found" in result["errors"][0]


def test_non_python_file(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("Hello World", encoding="utf-8")

    result = validate_python_syntax(str(file_path))

    assert result["status"] == "failed"
    assert "Only Python files" in result["errors"][0]
