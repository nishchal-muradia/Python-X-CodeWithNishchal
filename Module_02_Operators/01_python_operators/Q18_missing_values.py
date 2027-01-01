# Q18. Missing Values
# Question
# Evaluate the three comparisons separately.
# Given
# None is None
# 0 is None
# "" is not None
# What to find
# Write the three results.

zero = 0
empty = ""
print(None is None)
print(zero is None)
print(empty is not None)


# Explanation
# The results are True, False and True. is compares object identity, so use it to check
# for None.
