#! /usr/bin/env python3

import sys

in_venv = sys.prefix != sys.base_prefix

if in_venv:
    print("\nLABORATORY STATUS: The laboratory is sealed\n")
else:
    print("\nLABORATORY STATUS: You are working in the open\n")

print(f"Current Python: {sys.executable}")
print(f"Current prefix: {sys.prefix}")
print(f"Base prefix: {sys.base_prefix}")



