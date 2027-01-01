# Q33. Print a Butterfly Pattern
# Question
# Read N. Print a Butterfly Pattern with N rows from the top through the center.
# Sample input
# 5
# Sample output
# *        *
# **      **
# ***    ***
# ****  ****
# **********
# ****  ****
# ***    ***
# **      **
# *        *

size = int(input())
for row in range(1, size + 1):
    wing = "*" * row
    print(wing + " " * (2 * (size - row)) + wing)
for row in range(size - 1, 0, -1):
    wing = "*" * row
    print(wing + " " * (2 * (size - row)) + wing)


# Explanation
# The wings widen as the middle gap shrinks. Reverse that change below the middle.
