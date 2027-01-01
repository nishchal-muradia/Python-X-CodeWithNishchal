# Q10. Exactly One Day
# Question
# Write a program that reads two lines of space-separated integer badge IDs. Print a
# sorted list of people who attended exactly one of the two days. Repeats on one line
# count as one visit.
# Sample input
# 1 2 2 4
# 2 3 4
# Sample output
# [1, 3]

first = set(map(int, input().split()))
second = set(map(int, input().split()))
print(sorted(first ^ second))


# Explanation
# The symmetric difference contains badges present in exactly one set.
