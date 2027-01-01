# Q4. Recursive Digit Sum
# Question
# Write a recursive function that returns the sum of the digits of a nonnegative integer
# less than one million. Return the number itself as the base case when it has one digit.
# Use remainder and floor division in the recursive step.
# Sample input
# 1208
# Sample output
# 11

def digit_sum(number):
    if number < 10:
        return number
    return number % 10 + digit_sum(number // 10)


print(digit_sum(int(input())))


# Explanation
# Add the last digit to the sum of the remaining digits. A one-digit number is its own
# sum.
