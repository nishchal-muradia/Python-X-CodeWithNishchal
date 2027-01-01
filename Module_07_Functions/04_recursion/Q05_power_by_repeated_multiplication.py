# Q5. Power by Repeated Multiplication
# Question
# Write a recursive function that returns the integer base raised to a nonnegative
# exponent from 0 through 20. Return 1 for exponent 0 and use one multiplication per
# recursive call without using the power operator.
# Sample input
# 3 4
# Sample output
# 81

def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)


base, exponent = map(int, input().split())
print(power(base, exponent))


# Explanation
# Lower the exponent by one in each call and multiply the result by the base. Exponent
# zero returns 1.
