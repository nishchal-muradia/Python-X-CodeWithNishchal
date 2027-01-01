# Q3. Rectangle Object
# Question
# Write a program with a Rectangle class that stores positive integer width and height.
# Add methods that return the area and perimeter. Read both dimensions and print the two
# results on separate lines.
# Sample input
# 5 3
# Sample output
# Area: 15
# Perimeter: 16

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


width, height = map(int, input().split())
rectangle = Rectangle(width, height)
print("Area:", rectangle.area())
print("Perimeter:", rectangle.perimeter())


# Explanation
# Both methods use the same stored dimensions. One multiplies them and the other adds both
# pairs of sides.
