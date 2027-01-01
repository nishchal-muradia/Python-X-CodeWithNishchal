# Q1. Stop at the Limit
# Question
# Write a program that reads a positive number n. Visit 1 through n with a for loop, but
# use break to stop before printing 7. Print the visited values separated by spaces.
# Sample input
# 9
# Sample output
# 1 2 3 4 5 6

limit = int(input())
values = []
for number in range(1, limit + 1):
    if number == 7:
        break
    values.append(str(number))
print(" ".join(values))


# Explanation
# The break runs before 7 can be saved, so the last possible output is 6.
