# Q29. Print a Hollow Right Triangle
# Question
# Read the number of rows N. Print a Hollow Right Triangle.
# Sample input
# 5
# Sample output
# *
# **
# * *
# *  *
# *****

size = int(input())
for row in range(1, size + 1):
    if row <= 2 or row == size:
        print("*" * row)
    else:
        print("*" + " " * (row - 2) + "*")


# Explanation
# The first and final rows are solid. Each other row has a star at both ends.
