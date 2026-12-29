#! /usr/bin/env python3

import random


NAMES = ["Lootgoblin", "sirwhiff", "Oopsmage", "grannycrit", "Bonk", "hexbert"]


def main() -> None:
    capitalized = [name.capitalize() for name in NAMES]
    was_capitalized = [name for name in NAMES if name[0].isupper()]
    score_dict = {name: random.randrange(1000) for name in capitalized}
    average = sum(score_dict[name] for name in score_dict) / len(score_dict)
    high_scores = {
        name: score_dict[name] for name in score_dict
        if score_dict[name] > average
    }
    print("=== Game Data Alchemist ===")
    print(f"\nInitial list of players: {NAMES}")
    print(f"\nNew list with all names capitalized: {capitalized}")
    print(f"\nNew list of capitalized names only: {was_capitalized}")
    print(f"\nScore dict: {score_dict}")
    print(f"\nScore average is {average:.2f}")
    print(f"\nHigh scores: {high_scores}")


if __name__ == "__main__":
    main()
