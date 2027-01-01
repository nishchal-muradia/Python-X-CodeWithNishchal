# Q11. Shallow and Deep Copies
# Question
# Write a program that creates the fixed nested list shown. Make a shallow copy with
# copy() and a deep copy with copy.deepcopy(). Change the first value of the first row
# through the shallow copy. Print the original, the shallow copy and the deep copy.
# Sample input
# Fixed list: [[1, 2], [3, 4]]. New value: 99
# Sample output
# [[99, 2], [3, 4]]
# [[99, 2], [3, 4]]
# [[1, 2], [3, 4]]

from copy import deepcopy

original = [[1, 2], [3, 4]]
shallow = original.copy()
deep = deepcopy(original)
shallow[0][0] = 99
print(original)
print(shallow)
print(deep)


# Explanation
# The shallow copy shares the inner rows with the original. deepcopy copies those rows
# too.
