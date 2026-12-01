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


if __name__ == '__main__':
    human = Human ()
    human.display()
