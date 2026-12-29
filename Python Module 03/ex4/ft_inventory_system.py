#! /usr/bin/env python3
import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        try:
            name, quantity_text = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue

        if not name.strip():
            print(f"Error - invalid parameter '{arg}'")
            continue

        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue

        try:
            quantity = int(quantity_text)
        except ValueError as error:
            print(f"Quantity error for '{name}': {error}")
            continue

        inventory[name] = quantity

    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory(sys.argv[1:])
    items = list(inventory.keys())
    total = sum(inventory.values())

    print(f"Got inventory: {inventory}")
    print(f"Item list: {items}")
    print(f"Total quantity of the {len(items)} items: {total}")

    if total != 0:
        for name in items:
            percentage = round(inventory[name] / total * 100, 1)
            print(f"Item {name} represents {percentage}%")

    if items:
        most = items[0]
        least = items[0]

        for name in items[1:]:
            if inventory[name] > inventory[most]:
                most = name
            if inventory[name] < inventory[least]:
                least = name

        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")

    new_item = "magic_item"
    suffix = 1
    while new_item in inventory:
        new_item = f"magic_item_{suffix}"
        suffix += 1

    inventory.update({new_item: 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
