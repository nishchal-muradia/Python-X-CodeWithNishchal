# Q6. Flatten Two Rows
# Question
# Write a program that reads two rows of space-separated integers, with blank rows
# allowed. Store them as a list of two lists. Use one list comprehension with two for
# clauses to print all the numbers in row order.
# Sample input
# 1 2 3
# 4 5
# Sample output
# [1, 2, 3, 4, 5]

first = list(map(int, input().split()))
second = list(map(int, input().split()))
rows = [first, second]
flat = [number for row in rows for number in row]
print(flat)


# Explanation
# The first for visits the rows. The second visits the numbers in each row.
