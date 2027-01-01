# Q4. Print a Square of Stars
# Question
# Read the number of rows N. Print a Square of Stars.
# Sample input
# 5
# Sample output
# *****
# *****
# *****
# *****
# *****

size = int(input())
for row in range(size):
    print("*" * size)


# Explanation
# Print N rows with N stars in each row.
