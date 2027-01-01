# Q10. Print Stars in Even Numbers
# Question
# Read the number of rows N. Print Stars in Even Numbers.
# Sample input
# 5
# Sample output
# **
# ****
# ******
# ********
# **********

size = int(input())
for row in range(1, size + 1):
    print("*" * (2 * row))


# Explanation
# Multiply the row number by two to get the number of stars.
