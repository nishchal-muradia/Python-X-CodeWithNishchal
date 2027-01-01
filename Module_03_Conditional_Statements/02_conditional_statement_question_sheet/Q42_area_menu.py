# Q42. Area Menu
# Question
# Use match-case. Match menu choices 1 for circle, 2 for rectangle, 3 for triangle, and 4
# to exit. Read only the dimensions for the selected shape.
# Sample input
# 3
# 8 4
# Sample output
# 16.00

from math import pi

try:
    choice = int(input())
except ValueError:
    print("Invalid input")
else:
    match choice:
        case 1:
            try:
                radius = float(input())
            except ValueError:
                print("Invalid input")
            else:
                if radius <= 0:
                    print("Invalid input")
                else:
                    print(f"{pi * radius * radius:.2f}")
        case 2:
            try:
                length, width = map(float, input().split())
            except ValueError:
                print("Invalid input")
            else:
                if length <= 0 or width <= 0:
                    print("Invalid input")
                else:
                    print(f"{length * width:.2f}")
        case 3:
            try:
                base, height = map(float, input().split())
            except ValueError:
                print("Invalid input")
            else:
                if base <= 0 or height <= 0:
                    print("Invalid input")
                else:
                    print(f"{base * height / 2:.2f}")
        case 4:
            print("Exit")
        case _:
            print('Invalid input')


# Explanation
# Each case reads the matching shape dimensions and applies its area formula.
