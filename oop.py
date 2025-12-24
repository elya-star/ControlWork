# 1 задание

class Person:
    def __init__(self):
        self.__age = 0
    def set_age(self, age):
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным")
        self.__age = age
    def get_age(self):
        return self.__age

p = Person()
p.set_age(20)
print(p.get_age())
# p.set_age(-3)

# Задание 2

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal"

class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"

dog = Dog("Bob")
print(dog.name, dog.speak())
cat = Cat("Pufic")
print(cat.name, cat.speak())

# 3 Задание

class Vehicle:
    def move(self):
        return "Vehicle is moving"

class Car(Vehicle):
    def move(self):
        return "Car is driving"

class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is pedaling"

car = Car()
bike = Bicycle()
print(car.move())
print(bike.move())

# 4 Задание

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

rect = Rectangle(10, 20)
circle = Circle(7)
print(rect.area())
print(circle.area())




