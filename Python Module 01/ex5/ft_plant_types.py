class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self._age = age
        if (age < 0):
            self._age = 0
            print(f"{self.name}: Error, age can't be negative, so it will be set to zero")
        self._height = height
        if (height < 0):
            self._height = 0
            print(f"{self.name}: Error, height can't be negative, so it will be set to zero")
        print(f"Plant created: {self.name}: {self._height}cm, {self._age} days old\n")

    def get_age(self):
        return self._age

    def set_age(self, age):
        if (age >= 0):
            self._age = age
            print(f"Age updated: {self._age}")
        else:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected\n")

    def get_height(self):
        return self._height

    def set_height(self, height):
        if (height >= 0):
            self._height = height
            print(f"Height updated: {self._height}\n")
        else:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected\n")
    def show(self):
        print(f"Current state: {self.name}: {self._height}cm, {self._age} days old")

class Flower(Plant):
    def __init__(self, name, height, age, color, bloomed):
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def show(self):
        super().show
        print(f"    Color: {self.color}")
        if (self._bloomed):
            print(f"{self.name}: is blooming beautifully!")
        else:
            print(f"{self.name}: has not bloomed yet")

    def bloom(self):
        self._bloomed = True

class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def show(self):
            super().show
            print(f"    Trunk diameter: {self._trunk_diameter}")

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade of {self._height} long"
            f"and {self._trunk_diameter}cm wide."
        )

class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

