# Q5. Find a, b and c
# Question
# Run the statements in order. Find the final values of the three variables.
# Given
# a = 5
# b = a
# a += 1
# c = a - 1
# b -= 2
# What to find
# Write the final values of a, b and c.

a = 5
b = a
a += 1
c = a - 1
b -= 2
print(a, b, c)


# Explanation
# The final values are a = 6, b = 3 and c = 5. Updating a does not update the integer
# already assigned to b.
