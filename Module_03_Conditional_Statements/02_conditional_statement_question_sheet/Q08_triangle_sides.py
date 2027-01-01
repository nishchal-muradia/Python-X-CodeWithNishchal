# Q8. Triangle Sides
# Question
# Use if statements. Read three sides on one line and check whether they can form a
# triangle.
# Sample input
# 3 4 5
# Sample output
# Valid triangle

try:
    a, b, c = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    valid = a + b > c and a + c > b and b + c > a
    if valid:
        print("Valid triangle")
    if not valid:
        print("Invalid triangle")


# Explanation
# Each pair of sides must add up to more than the third side.
