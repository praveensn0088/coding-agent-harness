
from harness.tools.filesystem import list_files


def main():
    print("Workspace contents:")

    result = list_files.invoke({"directory": "."})

    for item in result:
        print(item)

    print("\nSecurity boundary test:")

    result = list_files.invoke({"directory": "../../"})

    for item in result:
        print(item)


if __name__ == "__main__":
    main()
