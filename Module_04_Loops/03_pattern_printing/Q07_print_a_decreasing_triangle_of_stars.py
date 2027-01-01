# Q7. Print a Decreasing Triangle of Stars
# Question
# Read the number of rows N. Print a Decreasing Triangle of Stars.
# Sample input
# 5
# Sample output
# *****
# ****
# ***
# **
# *

size = int(input())
for row in range(size, 0, -1):
    print("*" * row)


# Explanation
# Start with the longest row and reduce its length by one at a time.
