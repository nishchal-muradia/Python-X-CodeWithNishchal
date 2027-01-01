# Q34. Print an Hourglass Pattern
# Question
# Read N. Print an Hourglass Pattern with N rows from the top through the center.
# Sample input
# 5
# Sample output
# *********
#  *******
#   *****
#    ***
#     *
#    ***
#   *****
#  *******
# *********

size = int(input())
for row in range(size, 0, -1):
    print(" " * (size - row) + "*" * (2 * row - 1))
for row in range(2, size + 1):
    print(" " * (size - row) + "*" * (2 * row - 1))


# Explanation
# Draw an inverted pyramid and then widen it again. Print the center star once.
