class Human:
    max_energy = 100
    def __init__(self, name = 'Human', age = 0 , energy= "max_energy"):
        self.name = name
        self.age = age
        self.energy = energy

    def display(self):
        print(f"human{self.name} ")

    def __repr__(self):
        return f"Human {self.name} age={self.age} energy={self.energy}"

    def __str__(self):
        return f"Human {self.name} age={self.age} energy={self.energy}"

human1 = Human ()
print (repr(human1))
if __name__ == '__main__':
    human2 = Human (name = 'Human')
    human1 = Human()
    print(repr(human2))
