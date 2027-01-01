# Q24. Logical Precedence
# Question
# Evaluate each expression. Pay attention to which operators are evaluated first.
# Given
# True or False and False
# (True or False) and False
# not False and False
# What to find
# Write the three results in order.

print(True or False and False)
print((True or False) and False)
print(not False and False)


# Explanation
# The results are True, False and False. not is evaluated before and, and and before or.
