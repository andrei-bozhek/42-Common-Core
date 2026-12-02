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
        print(
            f"Plant created: "
            f"{self.name}: {self._height}cm, {self._age} days old\n"
        )

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> None:
        if (age >= 0):
            self._age = age
            print(f"Age updated: {self._age}")
        else:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected\n")

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if (height >= 0):
            self._height = height
            print(f"Height updated: {self._height}\n")
        else:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected\n")

    def show(self) -> None:
        print(
            f"Current state: "
            f"{self.name}: {self._height}cm, {self._age} days old"
        )


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 20, 30)
    rose.set_age(90)
    rose.set_height(1000)
    rose.set_age(1)
    rose.set_height(14)
    rose.set_age(-1)
    rose.set_height(-3)
    cactus = Plant("Cactus", -5, 1)
    sunflower = Plant("Sunflower", 70, -10)
    rose.show()
    cactus.show()
    sunflower.show()


if __name__ == "__main__":
    main()
