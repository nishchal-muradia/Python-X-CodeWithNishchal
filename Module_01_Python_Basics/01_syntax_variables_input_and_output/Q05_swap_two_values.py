# Q5. Swap Two Values
# Question
# Write a program that reads two integers. Swap the values of the variables using Python's
# multiple assignment and print them on one line.
# Sample input
# 3 8
# Sample output
# 8 3

first_text, second_text = input().split()
first = int(first_text)
second = int(second_text)
first, second = second, first
print(first, second)


# Explanation
# Python reads both old values before assigning them in reverse order.
