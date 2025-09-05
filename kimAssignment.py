#Question 1
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start_engine(self):
        return f"In this {self.brand} {self.model}, there are subclasses: Car and Bike."

class Car(Vehicle):
    def start_engine(self):
        return f"The car {self.brand} {self.model} is durable but lacks luxury comfort."

class Bike(Vehicle):
    def start_engine(self):
        return f"The bike {self.brand} {self.model} is an American fast motorcycle with a powerful engine."

# Instantiating and printing details
vehicle = Vehicle('Generic', 'Model')
car = Car('Audi', 'RS3')
bike = Bike('Harley', 'Sport 500')

print(vehicle.start_engine())
print(car.start_engine())
print(bike.start_engine())

#question 2
import math

class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, length):
        self.width = width
        self.length = length

    def area(self):
        return self.width * self.length

def total_area(shapes):
    return sum(shape.area() for shape in shapes)


myshapes = [Circle(10), Rectangle(3, 4), Circle(8)]
print("Total area:", total_area(myshapes))

#question3
class Shape:
    def __init__(self):
        print("Shape __init__ called")

    @staticmethod
    def calculate_area():
        print("Shape calculate_area (base method) called")

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__()
        self.width = width
        self.height = height

    def calculate_area(self):
        super().calculate_area()

        area = self.width * self.height
        print(f"Rectangle area: {area}")
        return area


rect = Rectangle(5, 10)
rect.calculate_area()

#question4
class Animal:
    def make_sound(self):
        pass


class Dog(Animal):
    def make_sound(self):
        return "Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"


def process_sound(sound_object):
    print(sound_object.make_sound())


dog = Dog()
cat = Cat()

process_sound(dog)
process_sound(cat)

#question5
from abc import ABC, abstractmethod


class FileHandler(ABC):
    @abstractmethod
    def read(self):
        """Reads the content of a file."""
        pass

    @abstractmethod
    def write(self, data):
        """Writes data to a file."""
        pass


class TextFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        with open(self.filename, 'r') as file:
            return file.read()

    def write(self, data):
        with open(self.filename, 'w') as file:
            file.write(data)


class BinaryFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        with open(self.filename, 'rb') as file:
            return file.read()

    def write(self, data):
        with open(self.filename, 'wb') as file:
            file.write(data)


text_handler = TextFileHandler('example.txt')
text_handler.write("This is a text file.")
print("Text File Content:", text_handler.read())


binary_handler = BinaryFileHandler('example.bin')
binary_handler.write(b"This is a binary file.")
print("Binary File Content:", binary_handler.read())





