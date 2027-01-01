# Q7. Sum of Multiples
# Question
# Write a program that reads a nonnegative maximum and a positive divisor. Loop from 1
# through the maximum and add only numbers divisible by the divisor. Print the sum, or 0
# when none qualify.
# Sample input
# 10 3
# Sample output
# 18

limit_text, divisor_text = input().split()
limit = int(limit_text)
divisor = int(divisor_text)
total = 0
for number in range(1, limit + 1):
    if number % divisor == 0:
        total += number
print(total)


# Explanation
# A multiple has a remainder of zero when divided by the divisor.
