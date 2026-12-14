*This project has been created as part of the 42 curriculum by abozhek.*

English | [日本語](README.ja.md)

# Python Module 02 — Garden Guardian

## Description

Garden Guardian introduces Python exception handling through garden monitoring
and watering scenarios. The five exercises cover temperature validation,
built-in exceptions, custom exception classes, and cleanup with `finally`.
Each script demonstrates how to handle errors and continue running.

## Exercises

| Exercise | Source | Task |
| --- | --- | --- |
| ex0 | [`ft_first_exception.py`](ex0/ft_first_exception.py) | Convert a temperature string to an integer and catch `ValueError` for invalid input. |
| ex1 | [`ft_raise_exception.py`](ex1/ft_raise_exception.py) | Accept temperatures from 0 to 40°C inclusive and raise `ValueError` for values outside that range. |
| ex2 | [`ft_different_errors.py`](ex2/ft_different_errors.py) | Trigger and catch `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, and `TypeError`, then demonstrate a successful operation. |
| ex3 | [`ft_custom_errors.py`](ex3/ft_custom_errors.py) | Define `GardenError`, `PlantError`, and `WaterError` with default messages, and catch specific errors through their shared parent class. |
| ex4 | [`ft_finally_block.py`](ex4/ft_finally_block.py) | Validate plant names before watering and use `finally` to close the watering system on success and before returning after an error. |

## Instructions

Use Python 3.10 or later. From the repository root, change to the module
directory and run the exercise you want to try. Each script runs directly.

```sh
cd "Python Module 02"
python3 ex4/ft_finally_block.py
```

To run all five exercises from the module directory:

```sh
for script in ex[0-4]/ft_*.py; do
    python3 "$script" || break
done
```

### Code Checks

With `flake8` and `mypy` installed, run these commands from the module directory.

```sh
flake8 ex[0-4]/ft_*.py
mypy --disallow-untyped-defs ex[0-4]/ft_*.py
```

In ex2, `mypy` reports the intentional addition of a string and an integer.
The subject explicitly requires keeping this faulty operation to demonstrate
`TypeError`; the script catches the exception at runtime.

## Resources

- **42 Garden Guardian subject** — Exercise requirements and sample output. [PDF](../subjects/Python%20Module%2002.pdf)
- **GeeksforGeeks** — Programming tutorials and examples, including object-oriented Python. [GeeksforGeeks](https://www.geeksforgeeks.org/)
- **W3Schools** — Python tutorials with examples of classes and inheritance. [Python Tutorial](https://www.w3schools.com/python/)

### AI Usage

AI helped explain Python concepts.
