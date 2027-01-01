# Q6. Unique in Arrival Order
# Question
# Write a program that reads space-separated integers and builds a list containing each
# value once. Preserve first appearance order using only lists and loops.
# Sample input
# 4 2 4 1 2
# Sample output
# [4, 2, 1]

numbers = list(map(int, input().split()))
unique = []
for number in numbers:
    if number not in unique:
        unique.append(number)
print(unique)


# Explanation
# Append a value only the first time it appears.
