# Q4. Find All Positions
# Question
# Write a program that reads space-separated integers on the first line and a target
# integer on the second. Print a list of every zero-based position where the target
# occurs. Print an empty list when there is no match.
# Sample input
# 7 3 7 2 7
# 7
# Sample output
# [0, 2, 4]

numbers = list(map(int, input().split()))
target = int(input())
positions = []
for index in range(len(numbers)):
    if numbers[index] == target:
        positions.append(index)
print(positions)


# Explanation
# Loop through the indices and append an index whenever its value matches the target.
