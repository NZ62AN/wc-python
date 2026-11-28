import sys
from pathlib import Path


def main():
    args = sys.argv[1:]

    print(args)

    sources = args if len(args) else "-"

    for source in sources:
        contents = read_inputs(source)
        print(contents.strip())

    # print(f"Words: {words}")


def read_inputs(source: str):
    if source == "-":
        print("Enter text, then press Ctrl+D (macOS/Linux).", file=sys.stderr)
        return sys.stdin.read()

    file = Path(source)
    if not file.is_file():
        print(f"Error File not found: {file}")
        sys.exit(1)

    with open(file, mode="+r") as f:
        return f.read()


if __name__ == "__main__":
    main()
