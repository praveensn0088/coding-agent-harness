
from harness.tools.terminal import run_command


def main():
    print("Test 1: Run approved pytest command")

    result = run_command.invoke({
        "command": "python -m pytest",
    })
    print(result)

    print("\nTest 2: Reject unapproved command")

    result = run_command.invoke({
        "command": "python -c print('hello')",
    })
    print(result)


if __name__ == "__main__":
    main()
