class Human:
    max_energy = 100

    def __init__(self, name = "human", age = 0, energy = "max_energy"):
        self.name = name
        self.age = age
        self.energy = energy

    def grow (self):
         self.age +=1

    def eat(self, amount):
        potential_energy = self.energy + amount
        if potential_energy > Human.max_energy:
            Human.max_energy = potential_energy
            return potential_energy - Human.max_energy
        else:
            self.energy = potential_energy
            return  0


    def move (self, distance):
        self.distance = self.energy - distance
        if self.energy <  0 :
            self.energy = 0
            return self.energy - potential_energy
        else:
            self.energy = potential_energy
            return 0



