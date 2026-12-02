*This project has been created as part of the 42 curriculum by abozhek.*

English | [日本語](README.ja.md)

# Python Module 01 — Code Cultivation

## Description

Code Cultivation introduces object-oriented Python through a community garden.
The seven exercises progress from a simple plant registry to growth simulation,
encapsulation, inheritance, and per-plant statistics.

## Exercises

| Exercise | Source | Task |
| --- | --- | --- |
| ex0 | [`ft_garden_intro.py`](ex0/ft_garden_intro.py) | Display a plant's name, height, and age when the script runs directly. |
| ex1 | [`ft_garden_data.py`](ex1/ft_garden_data.py) | Model three plants with a shared `Plant` class and display them with `show()`. |
| ex2 | [`ft_plant_growth.py`](ex2/ft_plant_growth.py) | Simulate seven days of growth and aging, then report the total increase in height. |
| ex3 | [`ft_plant_factory.py`](ex3/ft_plant_factory.py) | Initialize five different plants with their starting values and display them. |
| ex4 | [`ft_garden_security.py`](ex4/ft_garden_security.py) | Use getters and setters to manage height and age and reject negative values. |
| ex5 | [`ft_plant_types.py`](ex5/ft_plant_types.py) | Extend `Plant` with flowers that bloom, trees that produce shade, and vegetables whose nutritional value increases as they grow. |
| ex6 | [`ft_garden_analytics.py`](ex6/ft_garden_analytics.py) | Track method calls for each plant, display seeds after flowering, check whether an age exceeds one year, and create an anonymous plant. |

## Instructions

Use Python 3.10 or later. From the repository root, change to the module
directory and run the exercise you want to try. Each script runs directly.

```sh
cd "Python Module 01"
python3 ex6/ft_garden_analytics.py
```

To run all seven exercises from the module directory:

```sh
for script in ex[0-6]/ft_*.py; do
    python3 "$script" || break
done
```

### Code Checks

With `flake8` and `mypy` installed, run these commands from the module directory.

```sh
flake8 ex[0-6]/ft_*.py
mypy --disallow-untyped-defs ex[0-6]/ft_*.py
```

## Resources

- **42 Code Cultivation subject** — Exercise requirements and sample output. [PDF](../subjects/Python%20Module%2001.pdf)
- **GeeksforGeeks** — Programming tutorials and examples, including object-oriented Python. [GeeksforGeeks](https://www.geeksforgeeks.org/)
- **W3Schools** — Python tutorials with examples of classes and inheritance. [Python Tutorial](https://www.w3schools.com/python/)

### AI Usage

AI helped explain Python concepts.
