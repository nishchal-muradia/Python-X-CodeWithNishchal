# Q8. Use a Helper Twice
# Question
# Write a program that defines larger(a, b) and returns the larger number, or either value
# if equal. Read three integers and use two calls to the function to find the maximum.
# Print the result.
# Sample input
# 9 -1 12
# Sample output
# 12

def larger(a, b):
    if a >= b:
        return a
    return b


first, second, third = map(int, input().split())
larger_of_pair = larger(first, second)
print(larger(larger_of_pair, third))


# Explanation
# Find the larger of the first pair, then compare that result with the third number.
