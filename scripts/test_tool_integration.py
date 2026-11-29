
from harness.tools.filesystem import list_files
from harness.tools.search import search_code
from harness.tools.file_operations import write_file
from harness.tools.terminal import run_command
from harness.skills.loader import load_skill
from harness.tools.permissions import has_permission

from pathlib import Path
from harness.context.reader import WORKSPACE_ROOT

def main():
    print("=" * 60)
    print("CODING AGENT HARNESS - TOOL INTEGRATION TEST")
    print("=" * 60)

    # 1. Skill loader
    print("\n[1] Loading bug_fix skill")

    skill = load_skill("bug_fix")

    assert "Bug Fixing Skill" in skill
    print("PASS: Skill loaded successfully")

    # 2. Permission layer
    print("\n[2] Checking permissions")

    assert has_permission("read")
    assert has_permission("write")
    assert has_permission("execute")
    assert not has_permission("overwrite")

    print("PASS: Permissions verified")

    # 3. Filesystem tool
    print("\n[3] Listing workspace")

    files = list_files.invoke({"directory": "."})

    assert not any("Error:" in item for item in files)
    print("PASS: Workspace listing successful")

    # 4. Search existing code
    print("\n[4] Searching existing source code")

    results = search_code.invoke({
        "query": "def add",
        "directory": ".",
    })

    assert any("calculator.py" in item for item in results)
    print("PASS: Existing source code found")


    test_file = (WORKSPACE_ROOT / "integration_test" / "generated_demo.py").resolve()

    assert test_file.is_relative_to(WORKSPACE_ROOT.resolve())

    if test_file.exists():
        test_file.unlink()
        
    # 5. Write a new file
    print("\n[5] Creating integration test file")

    file_path = "integration_test/generated_demo.py"

    content = """def integration_demo():
                return "Harness integration successful"
            """

    result = write_file.invoke({
        "file_path": file_path,
        "content": content,
    })

    assert "Successfully created" in result
    print("PASS: File created")

    # 6. Search newly created file
    print("\n[6] Searching newly created file")

    results = search_code.invoke({
        "query": "Harness integration successful",
        "directory": ".",
    })

    assert any("generated_demo.py" in item for item in results)
    print("PASS: Newly created file found by search")

    # 7. Terminal execution
    print("\n[7] Executing approved pytest command")

    result = run_command.invoke({
        "command": "python -m pytest",
    })

    assert "Exit code: 0" in result
    print("PASS: Pytest executed successfully")

    # 8. Security validation
    print("\n[8] Testing security boundary")

    result = write_file.invoke({
        "file_path": "../../outside.py",
        "content": "# forbidden",
    })

    assert "Access outside workspace" in result
    print("PASS: Outside-workspace write rejected")

    print("\n" + "=" * 60)
    print("ALL TOOL INTEGRATION TESTS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    main()
