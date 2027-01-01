# Q11. Print Stars in Odd Numbers
# Question
# Read the number of rows N. Print Stars in Odd Numbers.
# Sample input
# 5
# Sample output
# *
# ***
# *****
# *******
# *********

size = int(input())
for row in range(1, size + 1):
    print("*" * (2 * row - 1))


# Explanation
# The expression 2 * row - 1 gives 1, 3, 5 and the following odd numbers.
