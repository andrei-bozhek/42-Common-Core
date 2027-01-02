*This project has been created as part of the 42 curriculum by abozhek.*

English | [日本語](README.ja.md)

# Python Module 02 — Garden Guardian

## Description

Input validation, built-in and custom exceptions, `raise`, `try/except`, and cleanup with `finally`.

## Exercises

| Exercise | Source | Task |
| --- | --- | --- |
| ex0 | [`ft_first_exception.py`](ex0/ft_first_exception.py) | Catch `ValueError` when converting a string to an integer. |
| ex1 | [`ft_raise_exception.py`](ex1/ft_raise_exception.py) | Raise `ValueError` for temperatures outside 0–40°C. |
| ex2 | [`ft_different_errors.py`](ex2/ft_different_errors.py) | Handle `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, and `TypeError`. |
| ex3 | [`ft_custom_errors.py`](ex3/ft_custom_errors.py) | Define custom exceptions and catch them through a shared base class. |
| ex4 | [`ft_finally_block.py`](ex4/ft_finally_block.py) | Use `finally` to close the watering system even if validation fails. |

## Instructions

Run one exercise from the module root with Python 3.10 or later.

```sh
python3 ex0/ft_first_exception.py
python3 ex1/ft_raise_exception.py
python3 ex2/ft_different_errors.py
python3 ex3/ft_custom_errors.py
python3 ex4/ft_finally_block.py
```

### Code Checks

From the module root:

```sh
flake8 .
mypy .
```

In ex2, `mypy` flags the intentional addition of a string and an integer. The script catches the resulting `TypeError`.

## Resources

- **42 Garden Guardian subject** — Exercise requirements and sample output. [PDF](../subjects/Python%20Module%2002.pdf)
- **GeeksforGeeks** — Programming tutorials and examples, including object-oriented Python. [GeeksforGeeks](https://www.geeksforgeeks.org/)
- **W3Schools** — Python tutorials with examples of classes and inheritance. [Python Tutorial](https://www.w3schools.com/python/)

### AI Usage

AI helped explain Python concepts.
