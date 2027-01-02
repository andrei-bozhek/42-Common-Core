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
        print("Usage: ft_archive_creation.py <file>")
        return

    path = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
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

    display_content(content)
    print(f"File '{path}' closed.")

    transformed = transform_data(content)
    print("\nTransform data:")
    display_content(transformed)

    try:
        destination = input("Enter new file name (or empty): ")
    except EOFError:
        destination = ""

    if not destination:
        print("Not saving data.")
        return

    print(f"Saving data to '{destination}'")
    try:
        archive = open(destination, "w")
        archive.write(transformed)
    except (OSError, UnicodeError) as error:
        print(f"Error saving file '{destination}': '{error}'")
        return
    finally:
        archive.close()

    print(f"Data saved in file '{destination}'.")


if __name__ == "__main__":
    main()
