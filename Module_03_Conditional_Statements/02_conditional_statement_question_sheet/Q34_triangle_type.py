# Q34. Triangle Type
# Question
# Use nested conditions. Read three integer sides on one line. Check triangle validity
# first. Classify valid triangles as Equilateral Triangle, Isosceles Triangle, or Scalene
# Triangle.
# Sample input
# 4 4 6
# Sample output
# Isosceles Triangle

try:
    a, b, c = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    if a + b > c and a + c > b and b + c > a:
        if a == b == c:
            print("Equilateral Triangle")
        elif a == b or a == c or b == c:
            print("Isosceles Triangle")
        else:
            print("Scalene Triangle")
    else:
        print("Invalid triangle")


# Explanation
# Only classify a valid triangle. Check three equal sides before checking any equal pair.
