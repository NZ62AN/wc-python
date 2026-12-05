import sys
from pathlib import Path


def main():
    args: list[str] = sys.argv[1:]

    sources = args if args else ["-"]

    show_name: bool = bool(args)

    exit_code = 0
    for source in sources:
        content = read_inputs(source)
        if content is None:
            exit_code = 1
            continue

        result = process_words(content)
        print_result(result, source, show_name)

    sys.exit(exit_code)


def process_words(content: str) -> tuple[int, int, int]:
    lines = content.count("\n")
    words = len(content.split())
    chars = len(content)

    return lines, words, chars


def print_result(result: tuple[int, int, int], file_name: str, show_name: bool) -> None:
    lines, words, chars = result
    width = 8
    row = f"{lines:>{width}}{words:>{width}}{chars:>{width}}"

    if show_name:
        row += f" {file_name}"

    print(row)


def read_inputs(source: str) -> str | None:
    if source == "-":
        print("Enter text, then press Ctrl+D (macOS/Linux).", file=sys.stderr)
        return sys.stdin.read()

    file = Path(source)
    if not file.is_file():
        print(f"Error File not found: {file}", file=sys.stderr)
        return None

    return file.read_text(encoding="utf-8")


if __name__ == "__main__":
    main()
