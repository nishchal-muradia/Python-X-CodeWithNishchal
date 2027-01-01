# Q13. Replace a Slice
# Question
# Write a program that reads a line containing at least four space-separated integers,
# then two replacement integers. Replace items at indices 1 and 2 using a slice
# assignment. Print the updated list.
# Sample input
# 1 2 3 4 5
# 9 8
# Sample output
# [1, 9, 8, 4, 5]

numbers = list(map(int, input().split()))
replacement = list(map(int, input().split()))
numbers[1:3] = replacement
print(numbers)


# Explanation
# The slice from 1 to 3 covers indices 1 and 2.
