#! /usr/bin/env python3

import sys


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    path = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{path}'")

    try:
        archive = open(path, "r")
    except (OSError, UnicodeError) as error:
        print(f"Error opening file '{path}': {error}")
        return

    try:
        content = archive.read()
    except (OSError, UnicodeError) as error:
        print(f"Error reading file '{path}': {error}")
        return
    finally:
        archive.close()

    print("---\n")
    print(content, end="")
    print("\n---")
    print(f"File '{path}' closed.")


if __name__ == "__main__":
    main()
