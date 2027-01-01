# Q23. Print an Alphabet Pyramid
# Question
# Read the number of rows N. Print an Alphabet Pyramid.
# Sample input
# 5
# Sample output
#     A
#    BBB
#   CCCCC
#  DDDDDDD
# EEEEEEEEE

size = int(input())
for row in range(1, size + 1):
    letter = chr(ord("A") + (row - 1) % 26)
    print(" " * (size - row) + letter * (2 * row - 1))


# Explanation
# Use the same letter across a row and center it with leading spaces.
