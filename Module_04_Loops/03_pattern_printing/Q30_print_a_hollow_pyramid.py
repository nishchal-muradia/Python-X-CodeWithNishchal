# Q30. Print a Hollow Pyramid
# Question
# Read the number of rows N. Print a Hollow Pyramid.
# Sample input
# 5
# Sample output
#     *
#    * *
#   *   *
#  *     *
# *********

size = int(input())
for row in range(1, size + 1):
    spaces = " " * (size - row)
    if row == size:
        print(spaces + "*" * (2 * row - 1))
    elif row == 1:
        print(spaces + "*")
    else:
        print(spaces + "*" + " " * (2 * row - 3) + "*")


# Explanation
# Print one top star, two edge stars on each inside row, and a solid bottom row.
