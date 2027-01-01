# Q6. Return a Boolean
# Question
# Write a program that defines is_even(number) and returns a Boolean. Read an integer and
# print the returned value from the caller.
# Sample input
# 0
# Sample output
# True

def is_even(number):
    return number % 2 == 0


number = int(input())
print(is_even(number))


# Explanation
# Comparing the remainder to zero already produces a Boolean.
