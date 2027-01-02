*This project has been created as part of the 42 curriculum by abozhek.*

English | [日本語](README.ja.md)

# Python Module 03 — Data Quest

## Description

Python lists, tuples, sets, dictionaries, generators, and comprehensions.

## Exercises

| Exercise | Source | Task |
| --- | --- | --- |
| ex0 | [`ft_command_quest.py`](ex0/ft_command_quest.py) | Read and count command-line arguments with `sys.argv`. |
| ex1 | [`ft_score_analytics.py`](ex1/ft_score_analytics.py) | Store integer scores in a list, handle invalid input with `try/except`, and calculate summary statistics. |
| ex2 | [`ft_coordinate_system.py`](ex2/ft_coordinate_system.py) | Unpack coordinate tuples and calculate the distance between two 3D points. |
| ex3 | [`ft_achievement_tracker.py`](ex3/ft_achievement_tracker.py) | Compute set unions, intersections, and differences. |
| ex4 | [`ft_inventory_system.py`](ex4/ft_inventory_system.py) | Parse `item:quantity` pairs into a dictionary and calculate inventory totals. |
| ex5 | [`ft_data_stream.py`](ex5/ft_data_stream.py) | Generate and consume events one at a time with `yield` and `next()`. |
| ex6 | [`ft_data_alchemist.py`](ex6/ft_data_alchemist.py) | Use list and dictionary comprehensions to transform names and filter scores. |

## Instructions

Run one exercise from the module root with Python 3.10 or later.

```sh
python3 ex0/ft_command_quest.py hello world 42
python3 ex1/ft_score_analytics.py 1500 2300 1800 2100 1950
python3 ex2/ft_coordinate_system.py
python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1 sword:2 hello key:value
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

You can also run the exercises directly:

```sh
chmod +x ex1/ft_score_analytics.py
./ex1/ft_score_analytics.py 1500 2300 1800 2100 1950
```

### Code Checks

From the module root:

```sh
flake8 .
mypy .
```

## Resources

- [42 — Data Quest (subject, PDF)](../subjects/Python%20Module%2003.pdf)
- **GeeksforGeeks** — Programming tutorials and examples, including object-oriented Python. [GeeksforGeeks](https://www.geeksforgeeks.org/)
- **W3Schools** — Python tutorials with examples of classes and inheritance. [Python Tutorial](https://www.w3schools.com/python/)

### AI Usage
