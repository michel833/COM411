class Human:
    max_energy = 100
    def __init__(self, name = 'Human', age = 0):
        self.name = name
        self.age = age
        self.energy = Human.max_energy

    def display(self):
        print(f"I am {self.name} ")

# activity 2: Magic Methods
    def __repr__(self):
        return f"Human(name={self.name}, age={self.age}, energy={self.energy})"
    def __str__(self):
        return f"My name is {self.name} and I am {self.age} years old, and my energy is {self.energy}"

# Activity 3: Instance Methods.
    def grow(self):
            self.age += 1

    def eat(self, amount):
            super_energy = self.energy + amount
            if super_energy > Human.max_energy:
                self.energy = super_energy
                return super_energy - Human.max_energy
            else:
                self.energy = super_energy
                return 0

    def move (self, distance):
        super_energy = self.energy - distance
        if super_energy < 0:
            self.energy = 0
            return self.energy - abs(super_energy)
        else:
            self.energy = super_energy
            return 0

    if __name__ == '__main__':
        Human = Human()
        print(repr(Human))
        Human.move(10)
        print(repr(Human))
        Human.eat(5)
        print(repr(Human))
        Human.eat(20)
        print(repr(Human))

