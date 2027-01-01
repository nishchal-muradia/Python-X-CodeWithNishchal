# Q32. Print a Rhombus of Stars
# Question
# Read the number of rows N. Print a Rhombus of Stars.
# Sample input
# 5
# Sample output
#     *****
#    *****
#   *****
#  *****
# *****

size = int(input())
for row in range(1, size + 1):
    print(" " * (size - row) + "*" * size)


# Explanation
# Print the same number of stars in each row, with one fewer leading space each time.
