*This project has been created as part of the 42 curriculum by abozhek.*

English | [日本語](README.ja.md)

# Python Module 00 — Growing Code

## Description

Console I/O, integer arithmetic, conditionals, loops, recursion, and type annotations.

## Exercises

| Exercise | Source | Task |
| --- | --- | --- |
| ex0 | [`ft_hello_garden.py`](ex0/ft_hello_garden.py) | Print a message with `print()`. |
| ex1 | [`ft_garden_name.py`](ex1/ft_garden_name.py) | Read a name with `input()` and format the output with an f-string. |
| ex2 | [`ft_plot_area.py`](ex2/ft_plot_area.py) | Convert two inputs to integers and multiply them to calculate area. |
| ex3 | [`ft_harvest_total.py`](ex3/ft_harvest_total.py) | Convert three daily weights to integers and calculate their sum. |
| ex4 | [`ft_plant_age.py`](ex4/ft_plant_age.py) | Use `if/else` to check whether a plant is over 60 days old. |
| ex5 | [`ft_water_reminder.py`](ex5/ft_water_reminder.py) | Compare the days since watering with a two-day threshold. |
| ex6 | [Iterative](ex6/ft_count_harvest_iterative.py), [recursive](ex6/ft_count_harvest_recursive.py) | Count days using a loop and a recursive function. |
| ex7 | [`ft_seed_inventory.py`](ex7/ft_seed_inventory.py) | Format inventory by unit using a function with type annotations. |

## Instructions

Run the test menu from the module root with Python 3.10 or later.

```sh
PYTHONPATH=ex0:ex1:ex2:ex3:ex4:ex5:ex6:ex7 python3 main.py
```

Choose `0`–`7` for one exercise or `a` for all exercises. Option `6` runs both implementations.

You can also call an exercise function directly:

```sh
python3 -c 'from ex0.ft_hello_garden import ft_hello_garden; ft_hello_garden()'
```

### Code Checks

From the module root:

```sh
flake8 .
mypy .
```

## Resources

- **42 Growing Code subject** — Exercise requirements and sample output. [PDF](../subjects/Python%20Module%2000.pdf)
- **W3Schools** — Python basics with examples and practice exercises. [Python Tutorial](https://www.w3schools.com/python/)

### AI Usage

No AI was used.
