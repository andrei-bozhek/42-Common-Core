#! /usr/bin/env python3

import sys


def display_content(content: str) -> None:
    print("---\n")
    print(content, end="")
    print("\n---")


def transform_data(content: str) -> str:
    if not content:
        return ""
    lines = content.split("\n")
    if content.endswith("\n"):
        return "#\n".join(lines[:-1]) + "#\n"
    return "#\n".join(lines) + "#"


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    path = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{path}'")

    try:
        archive = open(path, "r")
    except (OSError, UnicodeError) as error:
        print(
            f"[STDERR] Error opening file '{path}': {error}",
            file=sys.stderr
        )
        return

    try:
        content = archive.read()
    except (OSError, UnicodeError) as error:
        print(
            f"[STDERR] Error reading file '{path}': {error}",
            file=sys.stderr
        )
        return
    finally:
        archive.close()

    display_content(content)
    print(f"File '{path}' closed.")

    transformed = transform_data(content)
    print("\nTransform data:")
    display_content(transformed)

    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    destination = sys.stdin.readline().rstrip("\n")

    if not destination:
        print("Not saving data.")
        return

    print(f"Saving data to '{destination}'")

    try:
        output = open(destination, "w")
    except (OSError, UnicodeError) as error:
        print(f"[STDERR] Error opening file '{destination}': {error}",
              file=sys.stderr)
        print("Data not saved.")
        return

    try:
        output.write(transformed)
    except (OSError, UnicodeError) as error:
        print(f"[STDERR] Error writing file '{destination}': {error}",
              file=sys.stderr)
        print("Data not saved.")
        return
    finally:
        output.close()

    print(f"Data saved in file '{destination}'.")


if __name__ == "__main__":
    main()
