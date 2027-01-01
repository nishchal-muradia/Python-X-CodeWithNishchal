# Q31. Print a Hollow Diamond
# Question
# Read N. Print a Hollow Diamond with N rows from the top through the center.
# Sample input
# 5
# Sample output
#     *
#    * *
#   *   *
#  *     *
# *       *
#  *     *
#   *   *
#    * *
#     *

size = int(input())
for line in range(1, 2 * size):
    row = line
    if line > size:
        row = 2 * size - line
    spaces = " " * (size - row)
    if row == 1:
        print(spaces + "*")
    else:
        print(spaces + "*" + " " * (2 * row - 3) + "*")


# Explanation
# The rows widen and then narrow. Draw only the two edges of each row, or one star at a
# tip.
