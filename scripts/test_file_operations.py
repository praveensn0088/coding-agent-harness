
from harness.tools.file_operations import write_file


def main():
    test_path = "tool_test/generated_demo.py"

    content = """def greet(name: str) -> str:
    return f"Hello, {name}!"
"""

    print("Test 1: Create a new file")

    result = write_file.invoke({
        "file_path": test_path,
        "content": content,
    })
    print(result)

    print("\nTest 2: Prevent accidental overwrite")

    result = write_file.invoke({
        "file_path": test_path,
        "content": "# Updated content",
    })
    print(result)

    print("\nTest 3: Explicit overwrite")

    result = write_file.invoke({
        "file_path": test_path,
        "content": "# Updated content",
        "overwrite": True,
    })
    print(result)

    print("\nTest 4: Reject outside workspace")

    result = write_file.invoke({
        "file_path": "../../outside.py",
        "content": "# Not allowed",
    })
    print(result)

    print("\nTest 5: Reject unsupported file type")

    result = write_file.invoke({
        "file_path": "tool_test/example.txt",
        "content": "Not allowed",
    })
    print(result)


if __name__ == "__main__":
    main()
