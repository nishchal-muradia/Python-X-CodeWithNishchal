# Q2. Signed Division
# Question
# Evaluate each expression. Identify which results are integers and which are floats.
# Given
# -17 / 5
# -17 // 5
# -17 % 5
# 17 // -5
# 17 % -5
# What to find
# Write the value and type of each result.

for result in [-17 / 5, -17 // 5, -17 % 5, 17 // -5, 17 % -5]:
    print(result, type(result).__name__)


# Explanation
# The results are -3.4 (float), -4, 3, -4 and -3 (integers). Floor division rounds down
# and the remainder has the sign of the divisor when nonzero.
