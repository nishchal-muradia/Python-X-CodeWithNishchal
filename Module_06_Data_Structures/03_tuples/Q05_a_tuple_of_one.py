# Q5. A Tuple of One
# Question
# Write a program that reads one integer. Put it into a one-element tuple and print the
# tuple followed by its length on a separate line.
# Sample input
# 9
# Sample output
# (9,)
# 1

number = int(input())
single = (number,)
print(single)
print(len(single))


# Explanation
# The trailing comma creates a one-element tuple.
