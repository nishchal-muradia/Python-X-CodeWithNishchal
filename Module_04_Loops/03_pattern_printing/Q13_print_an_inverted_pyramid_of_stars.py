# Q13. Print an Inverted Pyramid of Stars
# Question
# Read the number of rows N. Print an Inverted Pyramid of Stars.
# Sample input
# 5
# Sample output
# *********
#  *******
#   *****
#    ***
#     *

size = int(input())
for row in range(size, 0, -1):
    spaces = " " * (size - row)
    stars = "*" * (2 * row - 1)
    print(spaces + stars)


# Explanation
# Start with the widest centered row and shrink it by two stars each time.
