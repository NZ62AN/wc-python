import sys
from pathlib import Path


def main():
    args = sys.argv[1:]

    if len(args) == 0:
        print("Usage: uv run main.py <file-name>")
        sys.exit(1)

    file_name = Path(args[0])

    if not file_name.is_file():
        print(f"Error file not found : {file_name}")
        sys.exit(1)

    with open(file_name, mode="+r") as f:
        contents = f.read()

    words: int = count_words(contents)

    print(f"Words: {words}")


def count_words(content: str):
    return len(content.strip().split(" "))


if __name__ == "__main__":
    main()
