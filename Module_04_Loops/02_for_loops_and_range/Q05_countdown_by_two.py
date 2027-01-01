# Q5. Countdown by Two
# Question
# Write a program that reads a nonnegative integer and prints a countdown in steps of two.
# Stop before the next number would be negative.
# Sample input
# 7
# Sample output
# 7 5 3 1

start = int(input())
values = []
for number in range(start, -1, -2):
    values.append(str(number))
print(" ".join(values))


# Explanation
# A step of -2 counts down by two. The excluded stop of -1 keeps the output nonnegative.
