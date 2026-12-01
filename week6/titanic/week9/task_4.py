from Human import Human
#from Robot import Robot


class PLanet :
    def __init__(self, name):
        self.name = name
        self.inhabitants = {"humans": [], "robot":[]}

    def __repr__(self):
        return f"planet(humans = {self.inhabitants["humans"]}, robots = {self.inhabitants["robot"]}"

    def __str__(self):
        return f"this planet has {len(self.inhabitants['humans'])} human planets, and {len(self.inhabitants['robot'])} robots"


    def add_human(self, human):
        self.inhabitants["humans"].append(human)

    def add_robot(self, robot):
        self.inhabitants["robot"].append(robot)

    def remove_human(self, human):
        self.inhabitants["humans"].remove(human)

    def remove_robot(self, robot):
        self.inhabitants["robot"].remove(robot)
if __name__ == "__main__":
    planet = PLanet("Earth")
    print(repr(planet))
    prins = Human("prins")
    planet.add_human(prins)
    print(repr(planet))
    print(planet)