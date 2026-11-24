class Human:
    max_energy = 100

    def __init__(self, name, age, energy):
        self.name = human
        self.age = 0
        self.energy = energy

    def __repr__(self):
        return f"Human({self.name}, {self.age}, {self.energy})"

    def __str__(self):
        return f"Human({self.name}, {self.age}, {self.energy})"
