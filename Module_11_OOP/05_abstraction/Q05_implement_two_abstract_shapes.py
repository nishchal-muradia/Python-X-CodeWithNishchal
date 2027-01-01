# Q5. Implement Two Abstract Shapes
# Question
# Define an abstract base class Shape with an abstract method area(). Implement it in
# Square and Rectangle. Read a side length and then a length-width pair, create both
# objects and print their areas in that order.
# Sample input
# 5
# 3 4
# Sample output
# 25
# 12

from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


side = int(input())
length, width = map(int, input().split())
square = Square(side)
rectangle = Rectangle(length, width)
print(square.area())
print(rectangle.area())


# Explanation
# Both classes implement area. Square uses one side length and Rectangle uses two
# dimensions.
