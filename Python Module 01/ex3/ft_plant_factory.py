class Plant:
    def __init__(self, name: str, height: float, age_days: int) -> None:
        self.name = name
        self.height = height
        self.age_days = age_days
        self.growth = 0.0

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age_days} days old")

    def grow(self) -> None:
        self.height += 0.5
        self.growth += 0.5

    def age(self) -> None:
        self.age_days += 1


def main() -> None:
    rose = Plant("Rose", 20, 30)
    oak = Plant("Oak", 120, 500)
    cactus = Plant("Cactus", 10, 80)
    sunflower = Plant("Sunflower", 70, 45)
    fern = Plant("Fern", 12, 200)
    print("=== Plant Factory Output ===")
    print("Created: ", end="")
    rose.show()
    print("Created: ", end="")
    oak.show()
    print("Created: ", end="")
    cactus.show()
    print("Created: ", end="")
    sunflower.show()
    print("Created: ", end="")
    fern.show()


if __name__ == "__main__":
    main()
