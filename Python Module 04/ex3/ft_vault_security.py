#! /usr/bin/env python3


def secure_archive(
    filename: str,
    mode: str = "r",
    content: str = ""
) -> tuple[bool, str]:
    if mode not in ("r", "w"):
        return False, f"Unsupported mode: {mode!r}"
    try:
        with open(filename, mode) as archive:
            if mode == "r":
                result = archive.read()
            else:
                archive.write(content)
                result = "Content successfully written to file"
    except (OSError, UnicodeError) as error:
        return False, f"{error}"
    return True, result


def main() -> None:
    print("=== Cyber Archives Security ===")
    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print("\nUsing 'secure_archive' to read a directory as a file:")
    print(secure_archive("."))
    print("\nUsing 'secure_archive' to read from a regular file:")
    success, content = secure_archive("ancient_fragment.txt")
    if not success:
        success, content = secure_archive(__file__)
    print((success, content))
    if success:
        print("\nUsing 'secure_archive' to write previous content:")
        print(secure_archive("recovered_archive.txt", "w", content))


if __name__ == "__main__":
    main()
