# Q6. Print an Increasing Triangle of Stars
# Question
# Read the number of rows N. Print an Increasing Triangle of Stars.
# Sample input
# 5
# Sample output
# *
# **
# ***
# ****
# *****

size = int(input())
for row in range(1, size + 1):
    print("*" * row)


# Explanation
# Row 1 has one star. Each following row has one more.
