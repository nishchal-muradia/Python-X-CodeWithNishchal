# Q12. Short-Circuiting
# Question
# Predict both results. For each expression, say whether 10 / 0 is evaluated.
# Given
# False and (10 / 0 > 2)
# True or (10 / 0 > 2)
# What to find
# Record each result or exception and whether the division runs.

print(False and (10 / 0 > 2))
print(True or (10 / 0 > 2))


# Explanation
# The results are False and True. The left operand already determines each result, so
# neither division runs.
