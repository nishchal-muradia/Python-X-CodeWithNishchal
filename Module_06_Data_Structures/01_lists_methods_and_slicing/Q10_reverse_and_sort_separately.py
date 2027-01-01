# Q10. Reverse and Sort Separately
# Question
# Write a program that reads a nonempty list of integers. Use reverse() on one copy and
# sort() on another copy. Print the original, the reversed copy and the sorted copy in
# that order.
# Sample input
# 9 2 5 2
# Sample output
# [9, 2, 5, 2]
# [2, 5, 2, 9]
# [2, 2, 5, 9]

original = list(map(int, input().split()))
reversed_numbers = original.copy()
sorted_numbers = original.copy()
reversed_numbers.reverse()
sorted_numbers.sort()
print(original)
print(reversed_numbers)
print(sorted_numbers)


# Explanation
# reverse and sort both change their list, so call each on its own copy.
