# Q11. Find Divisors
# Question
# Write a program that reads a positive integer and prints all its positive divisors in
# ascending order, including 1 and the input itself.
# Sample input
# 12
# Sample output
# 1 2 3 4 6 12

number = int(input())
divisors = []
for candidate in range(1, number + 1):
    if number % candidate == 0:
        divisors.append(str(candidate))
print(" ".join(divisors))


# Explanation
# Test every possible divisor from 1 to the number. Keep those with a zero remainder.
