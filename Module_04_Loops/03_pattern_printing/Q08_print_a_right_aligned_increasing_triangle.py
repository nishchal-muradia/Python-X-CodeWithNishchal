# Q8. Print a Right-Aligned Increasing Triangle
# Question
# Read the number of rows N. Print a Right-Aligned Increasing Triangle.
# Sample input
# 5
# Sample output
#     *
#    **
#   ***
#  ****
# *****

size = int(input())
for row in range(1, size + 1):
    print(" " * (size - row) + "*" * row)


# Explanation
# Fill the missing columns with spaces before printing the stars.
