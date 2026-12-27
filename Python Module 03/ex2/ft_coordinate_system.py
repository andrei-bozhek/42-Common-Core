#! /usr/bin/env python3
import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )

        try:
            x, y, z = coordinates.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        coordinates_list: list[float] = []

        try:
            for part in (x, y, z):
                coordinates_list.append(float(part))
        except ValueError as error:
            print(f"Error on parameter '{part}': {error}")
            continue
        return coordinates_list[0], coordinates_list[1], coordinates_list[2]


def find_distance(
    first: tuple[float, float, float],
    second: tuple[float, float, float]
) -> float:
    x1, y1, z1 = first
    x2, y2, z2 = second
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)


def main() -> None:
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")
    first = get_player_pos()
    print(f"Got a first tuple: {first}")
    x, y, z = first
    print(f"It includes: X={x}, Y={y}, Z={z}")
    center = (0.0, 0.0, 0.0)
    print(
        f"Distance to center: "
        f"{round(find_distance(first, center), 4)}"
    )
    print("\nGet a second set of coordinates")
    second = get_player_pos()
    print(
        f"Distance between the 2 sets of coordinates: "
        f"{round(find_distance(first, second), 4)}"
    )


if __name__ == "__main__":
    main()
