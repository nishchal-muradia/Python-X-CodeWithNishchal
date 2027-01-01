# Q28. Print a Hollow Square
# Question
# Read the number of rows N. Print a Hollow Square.
# Sample input
# 5
# Sample output
# *****
# *   *
# *   *
# *   *
# *****

size = int(input())
for row in range(1, size + 1):
    if row == 1 or row == size:
        print("*" * size)
    else:
        print("*" + " " * (size - 2) + "*")


# Explanation
# The first and last rows are solid. In the middle, draw only the two edge stars.
