# Q12. Print a Centered Pyramid of Stars
# Question
# Read the number of rows N. Print a Centered Pyramid of Stars.
# Sample input
# 5
# Sample output
#     *
#    ***
#   *****
#  *******
# *********

size = int(input())
for row in range(1, size + 1):
    spaces = " " * (size - row)
    stars = "*" * (2 * row - 1)
    print(spaces + stars)


# Explanation
# Each new row has one fewer leading space and two more stars.
