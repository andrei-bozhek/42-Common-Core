#! /usr/bin/env python3
import random


ACHIEVEMENTS_LIST = [
    "The Loremaster",
    "World Explorer",
    "What a Long, Strange Trip It's Been",
    "Insane in the Membrane",
    "Leeeeeeeeeeeeeroy!",
    "Going Down?",
    "Well Read",
    "Higher Learning",
    "The Immortal",
    "The Undying"
]


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 10)
    return set(random.sample(ACHIEVEMENTS_LIST, count))


def main() -> None:
    print("=== Achievement Tracker System ===\n")

    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    players = (
        ("Alice", alice),
        ("Bob", bob),
        ("Charlie", charlie),
        ("Dylan", dylan),
    )

    for name, achievements in players:
        print(f"Player {name}: {achievements}")

    all_earned = alice.union(bob, charlie, dylan)
    print(f"\nAll distinct achievements: {all_earned}")

    common = alice.intersection(bob, charlie, dylan)
    print(f"\nCommon achievements: {common}\n")

    for name, get in players:
        this_player_get = get
        for other_player_get, other_get in players:
            if other_player_get != name:
                this_player_get == this_player_get.difference(other_get)
        print(f"Only {name} has {this_player_get}")
    print()

    all_get = set(ACHIEVEMENTS_LIST)
    for name, get in players:
        missing = all_get.difference(get)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
