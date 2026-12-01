class Human:
    max_energy = 100
    def __init__(self, name = 'Human', age = 0):
        self.name = name
        self.age = age
        self.energy = Human.max_energy

    def display(self):
        print(f"I am {self.name} ")


if __name__ == '__main__':
    human = Human ()
    human.display()
