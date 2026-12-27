#! /usr/bin/env python3
import sys


def main() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if (len(sys.argv) > 1):
        print(f"Arguments received: {len(sys.argv) - 1}")
        i = 1
        for argument in sys.argv[1:]:
            print(f"Argument {i}: {argument}")
            i += 1
    else:
        print("No arguments provided!")
    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
