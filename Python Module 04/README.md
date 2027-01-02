*This project has been created as part of the 42 curriculum by abozhek.*

English | [日本語](README.ja.md)

# Python Module 04 — Data Archivist

## Description

Text file I/O, standard streams (`stdin`, `stdout`, `stderr`), context managers, and exception handling.

## Exercises

| Exercise | Source | Task |
| --- | --- | --- |
| ex0 | [`ft_ancient_text.py`](ex0/ft_ancient_text.py) | Open a text file, read its contents, and close it explicitly. |
| ex1 | [`ft_archive_creation.py`](ex1/ft_archive_creation.py) | Append `#` to each line and write the result to a file. |
| ex2 | [`ft_stream_management.py`](ex2/ft_stream_management.py) | Use `sys.stdin`, `sys.stdout`, and `sys.stderr` for input, output, and errors. |
| ex3 | [`ft_vault_security.py`](ex3/ft_vault_security.py) | Manage files with `with` and handle `OSError` and `UnicodeError`. |

## Instructions

Create a sample file in the directory where you run the script.

```sh
cat > ancient_fragment.txt <<'EOF'
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
EOF
```

Run one exercise from the module root with Python 3.10 or later.

```sh
python3 ex0/ft_ancient_text.py ancient_fragment.txt
python3 ex1/ft_archive_creation.py ancient_fragment.txt
python3 ex2/ft_stream_management.py ancient_fragment.txt
python3 ex3/ft_vault_security.py
```

You can also run the exercises directly:

```sh
chmod +x ex0/ft_ancient_text.py
./ex0/ft_ancient_text.py ancient_fragment.txt
```

### Code Checks

From the module root:

```sh
flake8 .
mypy .
```

## Resources

- [42 — Data Archivist (subject, PDF)](../subjects/Python%20Module%2004.pdf)
- **GeeksforGeeks** — Programming tutorials and examples, including object-oriented Python. [GeeksforGeeks](https://www.geeksforgeeks.org/)
- **W3Schools** — Python tutorials with examples of classes and inheritance. [Python Tutorial](https://www.w3schools.com/python/)

### AI Usage
