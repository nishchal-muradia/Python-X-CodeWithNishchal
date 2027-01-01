# Q6. Updating Three Numbers
# Question
# Find the final values of a, b and c after running all the statements.
# Given
# a, b, c = 6, 4, 2
# a *= c
# b **= c
# a /= b
# c += 1
# What to find
# Record a, b and c, including the type of a.

a, b, c = 6, 4, 2
a *= c
b **= c
a /= b
c += 1
print(a, b, c)
print(type(a).__name__)


# Explanation
# The final values are 0.75, 16 and 3. The / operation stores a float in a.
