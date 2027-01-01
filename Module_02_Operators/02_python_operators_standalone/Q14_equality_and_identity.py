# Q14. Equality and Identity
# Question
# Find what the last line prints. The first two statements create separate lists.
# Given
# a = [1, 2]
# b = [1, 2]
# c = a
# print(a == b, a is b, a is c)
# What to find
# Write the three Booleans in order.

a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b, a is c)


# Explanation
# The result is True False True. The first two lists have equal contents, and c refers to
# the same object as a.
