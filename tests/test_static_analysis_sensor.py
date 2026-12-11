
from harness.sensors.static_analysis import run_static_analysis


def test_clean_python_file(tmp_path):
    file_path = tmp_path / "clean.py"

    file_path.write_text(
        "def add(a, b):\n    return a + b\n",
        encoding="utf-8",
    )

    result = run_static_analysis(str(file_path))

    assert result["sensor"] == "static_analysis"
    assert result["status"] == "passed"
    assert result["errors"] == []


def test_unused_import_is_detected(tmp_path):
    file_path = tmp_path / "unused.py"

    file_path.write_text(
        "import os\n\n"
        "def add(a, b):\n"
        "    return a + b\n",
        encoding="utf-8",
    )

    result = run_static_analysis(str(file_path))

    assert result["status"] == "failed"
    assert any("F401" in error for error in result["errors"])


def test_missing_file(tmp_path):
    file_path = tmp_path / "missing.py"

    result = run_static_analysis(str(file_path))

    assert result["status"] == "failed"
    assert "File not found" in result["errors"][0]


def test_non_python_file(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("Hello", encoding="utf-8")

    result = run_static_analysis(str(file_path))

    assert result["status"] == "failed"
    assert "Python file is required" in result["errors"][0]
