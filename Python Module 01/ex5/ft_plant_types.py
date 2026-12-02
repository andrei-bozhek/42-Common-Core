class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._age = age
        if (age < 0):
            self._age = 0
            print(
                f"{self.name}: "
                f"Error, age can't be negative, so it will be set to zero"
            )
        self._height = height
        if (height < 0):
            self._height = 0
            print(
                f"{self.name}: "
                f"Error, height can't be negative, so it will be set to zero"
            )

    def show(self) -> None:
        print(
            f"Current state: "
            f"{self.name}: {self._height}cm, {self._age} days old"
        )


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f"    Color: {self._color}")
        if (self._bloomed):
            print(f"    {self.name}: is blooming beautifully!")
        else:
            print(f"    {self.name}: has not bloomed yet")

    def bloom(self) -> None:
        print(f"[asking the {self.name} to bloom]")
        self._bloomed = True


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"    Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self.name} to produce shade]")
        print(
            f"Tree {self.name} now produces a shade of {self._height}cm long "
            f"and {self._trunk_diameter}cm wide."
        )


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: float,
    ) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f"    Harvest season: {self._harvest_season}")
        print(f"    Nutritional value: {self._nutritional_value}")

    def age(self, days: int) -> None:
        self._age += days

    def grow(self, days: int) -> None:
        print(f"[make {self.name} grow and age for {days} days]")
        self._height += 1.5*days
        self._nutritional_value += 0.5*days
        self.age(days)


def main() -> None:
    print("=== Garden Plant Types ===")
    print("\n=== Flower")
    rose = Flower("Rose", 20, 10, "White")
    rose.show()
    rose.bloom()
    rose.show()
    print("\n=== Tree")
    oak = Tree("Oak", 200, 360, 8)
    oak.show()
    oak.produce_shade()
    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "May", 0)
    tomato.show()
    tomato.grow(20)
    tomato.show()


if __name__ == "__main__":
    main()
