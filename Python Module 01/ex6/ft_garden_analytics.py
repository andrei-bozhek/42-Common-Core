class Plant:
    def __init__(self, name, height, age):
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
        self._stats = Plant.Stats()

    def age(self, days):
        self._stats.count_age()
        self._age += days

    def grow(self, height_increase):
        self._stats.count_grow()
        self._height += height_increase

    def show(self):
        self._stats.count_show()
        print(
            f"Current state: "
            f"{self.name}: {self._height}cm, {self._age} days old"
        )

    def show_stats(self):
        self._stats.show()

    @staticmethod
    def is_older_than_a_year(age):
        return age > 365

    @classmethod
    def create_anonymous_plant(cls):
        return cls("anonymous", 0, 0)

    class Stats:
        def __init__(self):
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0
            self._produce_calls = 0

        def count_grow(self):
            self._grow_calls += 1

        def count_age(self):
            self._age_calls += 1

        def count_show(self):
            self._show_calls += 1

        def count_produce(self):
            self._produce_calls += 1

        def show(self):
            print(
                "Stats: "
                f"grow: {self._grow_calls}, "
                f"age: {self._age_calls}, "
                f"show: {self._show_calls}"
            )

        def show_shade(self):
            print(f"    shade: {self._produce_calls}")


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def show(self):
        super().show()
        print(f"    Color: {self._color}")
        if (self._bloomed):
            print(f"    {self.name}: is blooming beautifully!")
        else:
            print(f"    {self.name}: has not bloomed yet")

    def bloom(self):
        print(f"[asking the {self.name} to bloom]")
        self._bloomed = True


class Seed(Flower):
    def __init__(self, name, height, age, color, quantity):
        super().__init__(name, height, age, color)
        self._quantity = quantity

    def show(self):
        super().show()
        if (self._bloomed):
            print(f"    Seeds: {self._quantity}")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def show(self):
        super().show()
        print(f"    Trunk diameter: {self._trunk_diameter}cm")

    def show_stats(self):
        super().show_stats()
        self._stats.show_shade()

    def produce_shade(self):
        self._stats.count_produce()
        print(f"[asking the {self.name} to produce shade]")
        print(
            f"Tree {self.name} now produces a shade of {self._height}cm long "
            f"and {self._trunk_diameter}cm wide."
        )


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def show(self):
        super().show()
        print(f"    Harvest season: {self._harvest_season}")
        print(f"    Nutritional value: {self._nutritional_value}")

    def grow(self, days):
        print(f"[make {self.name} grow and age for {days} days]")
        super().grow(1.5*days)
        self._nutritional_value += 0.5*days
        self.age(days)


def display_stats(plant):
    plant.show_stats()


def main():
    print("=== Garden statistics ===")
    print("\n=== Check year-old")
    for age in (30, 400):
        result = Plant.is_older_than_a_year(age)
        print(f"Is {age} days more than a year? -> {result}")
    print("\n=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_stats(rose)
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    display_stats(rose)
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_stats(oak)
    oak.produce_shade()
    display_stats(oak)
    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", 42)
    sunflower.show()
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)
    print("\n=== Anonymous")
    plant = Plant.create_anonymous_plant()
    plant.show()
    display_stats(plant)


if __name__ == "__main__":
    main()
