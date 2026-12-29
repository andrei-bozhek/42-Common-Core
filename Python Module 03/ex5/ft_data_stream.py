#! /usr/bin/env python3

import random
from typing import Generator

PLAYERS = ["Loot Goblin", "Sir Miss-a-Lot", "Oops the Mage", "Granny Crit"]
ACTIONS = [
    "pulled the boss by sneezing",
    "healed a suspicious mushroom",
    "rolled a 1 on legendary loot",
    "challenged the raid leader to a dance-off",
    "used a health potion on a door",
    "blamed lag while standing in fire",
    "summoned a chicken instead of a demon",
    "sold the quest item to buy a hat",
    "tanked the boss with a frying pan",
    "went AFK to feed the raid boss",
    "put the healer on follow and fell off a cliff",
    "interrupted the boss with a strongly worded letter",
]

Event = tuple[str, str]


def gen_event() -> Generator[Event, None, None]:
    while True:
        name = random.choice(PLAYERS)
        action = random.choice(ACTIONS)
        yield name, action


def consume_event(events: list[Event]) -> Generator[Event, None, None]:
    while events:
        index = random.randrange(len(events))
        event = events[index]
        del events[index]
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    stream = gen_event()
    for index in range(1000):
        name, action = next(stream)
        print(f"Event {index}: Player {name} {action}")
    events = [next(stream) for _ in range(10)]
    print(f"\nBuilt list of 10 events: {events}")
    for event in consume_event(events):
        print(f"\nGot event from list: {event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    main()
