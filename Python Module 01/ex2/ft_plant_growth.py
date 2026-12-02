class Plant:
    def __init__(self, name, height, age_days):
        self.name = name
        self.height = height
        self.age_days = age_days
        self.growth = 0

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age_days} days old")

    def grow(self):
        self.height += 0.5
        self.growth += 0.5

    def age(self):
        self.age_days += 1


def main():
    rose = Plant("Rose", 12, 5)
    print("=== Garden Plant Registry ===")
    rose.show()
    day = 1
    while (day <= 7):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()
        day += 1
    print(f"Growth this week: {rose.growth}cm")


if __name__ == "__main__":
    main()
