from abc import ABC, abstractmethod


class Movable(ABC):
    @abstractmethod
    def move(self):
        pass

class Attackable(ABC):
    @abstractmethod
    def attack(target):
        pass

class Warrior(Movable, Attackable):
    def move(self):
        print("Warrior moves on the ground!")
    def attack(self, target):
        print("Warrior attacks " + target + "!")


class Magician(Movable, Attackable):
    def move(self):
        print("Magician teleports!")
    def attack(self, target):
        print("Magician casts a fireball at " + target + "!")

class Healler(Movable):
    def move(self):
        print("Healer runs to help!")


warrior = Warrior()
magician = Magician()
healer = Healler()
warrior.move()
warrior.attack("the enemy")
magician.move()
magician.attack("the enemy")
healer.move()