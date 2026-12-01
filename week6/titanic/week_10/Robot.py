class Robot:
    max_energy = 100

    def __init__(self, name='Robot', age=0):
        self.name = name
        self.age = age
        self.energy = 0

    def display(self):
        print(f"I am {self.name} ")

    def __repr__(self):
        return f"robot(name={self.name}, age={self.age}, energy={self.energy})"
    def __str__(self):
        return f"robot(name={self.name}, age={self.age} years old, energy={self.energy}) "

# Activity 3: Instance Methods
    def grow(self) :
        self.age += 1

    def eat(self, amount) :
        super_energy = self.energy + amount
        if super_energy > self.max_energy:
            self.energy = super_energy
            return super_energy - self.max_energy
        else:
            self.energy = super_energy
            return 0
if __name__ == '__main__':
    robot = Robot ()
    robot.display()