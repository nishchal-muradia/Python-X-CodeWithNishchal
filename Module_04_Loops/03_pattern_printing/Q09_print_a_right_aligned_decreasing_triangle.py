# Q9. Print a Right-Aligned Decreasing Triangle
# Question
# Read the number of rows N. Print a Right-Aligned Decreasing Triangle.
# Sample input
# 5
# Sample output
# *****
#  ****
#   ***
#    **
#     *

size = int(input())
for stars in range(size, 0, -1):
    print(" " * (size - stars) + "*" * stars)


# Explanation
# As the star count decreases, add more spaces on the left.
