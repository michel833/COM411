class Human:
    max_energy = 100
    def __init__(self, name = 'Human', age = 0 , energy= "max_energy"):
        self.name = name
        self.age = age
        self.energy = max_energy

    def __repr__(self):
        return f"Human {self.name} age={self.age} energy={self.energy}"

    def __str__(self):
        return f"Human {self.name} age={self.age} energy={self.energy}"

    def display(self):
        print(f"Iam {self.name} ")
