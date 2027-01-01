# Q3. Define an Abstract Contract
# Question
# Write a program with a Shape abstract base class declaring an abstract area() method.
# Implement it in a Square subclass. Read a positive integer side length, create a square
# and print its area.
# Sample input
# 6
# Sample output
# 36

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


square = Square(int(input()))
print(square.area())


# Explanation
# Shape requires an area method. Square supplies one that multiplies the side by itself.
