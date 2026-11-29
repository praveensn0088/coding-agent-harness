
from harness.tools.search import search_code


def main():
    print("Searching for 'def':")

    result = search_code.invoke({
        "query": "def",
        "directory": ".",
    })

    for item in result:
        print(item)

    print("\nSecurity boundary test:")

    result = search_code.invoke({
        "query": "def",
        "directory": "../../",
    })

    for item in result:
        print(item)


if __name__ == "__main__":
    main()
