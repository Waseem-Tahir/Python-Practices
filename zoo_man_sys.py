
from abc import ABC, abstractmethod


# Abstract Parent Class
class Animal(ABC):
    def __init__(self, energy):
        self.__energy = min(energy, 100)

    @abstractmethod
    def move(self):
        pass

    def feed(self, amount):
        self.__energy = min(self.__energy + amount, 100)
        print(f"Energy after feeding: {self.__energy}")

    def get_energy(self):
        return self.__energy

    def decrease_energy(self, amount):
        self.__energy = max(0, self.__energy - amount)


# Child Class: Lion
class Lion(Animal):
    def move(self):
        print("Running...")
        self.decrease_energy(5)


# Child Class: Bird
class Bird(Animal):
    def move(self):
        print("Flying...")
        self.decrease_energy(2)


# Creating objects
lion = Lion(energy=50)
bird = Bird(energy=30)


# Feeding animals
lion.feed(20)
bird.feed(15)


# Polymorphism
animals = [lion, bird]

for animal in animals:
    animal.move()
    print("Remaining energy:", animal.get_energy())