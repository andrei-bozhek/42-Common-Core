class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def main() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    try:
        print("Testing PlantError...")
        raise PlantError("The tomato plant is wilting!")
    except PlantError as error:
        print(f"Caught PlantError: {error}\n")
    try:
        print("Testing WaterError...")
        raise WaterError("Not enough water in the tank!")
    except WaterError as error:
        print(f"Caught WaterError: {error}\n")
    print("Testing catching all garden errors...")
    for problem in (
        PlantError("The tomato plant is wilting!"),
        WaterError("Not enough water in the tank!")
    ):
        try:
            raise problem
        except GardenError as error:
            print(f"Caught GardenError: {error}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
