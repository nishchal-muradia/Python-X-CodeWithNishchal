# Q26. Print a Full Diamond of Stars
# Question
# Read N. Print a Full Diamond of Stars with N rows from the top through the center.
# Sample input
# 5
# Sample output
#     *
#    ***
#   *****
#  *******
# *********
#  *******
#   *****
#    ***
#     *

size = int(input())
for row in range(1, size + 1):
    print(" " * (size - row) + "*" * (2 * row - 1))
for row in range(size - 1, 0, -1):
    print(" " * (size - row) + "*" * (2 * row - 1))


# Explanation
# Print a centered pyramid, then a smaller inverted pyramid underneath it.
