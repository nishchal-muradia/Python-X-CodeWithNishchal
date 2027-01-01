# Q5. Return a Conversion
# Question
# Write a program that defines to_minutes(hours) to return whole hours converted to
# minutes. Read a nonnegative integer, call the function and print the returned number.
# Sample input
# 3
# Sample output
# 180

def to_minutes(hours):
    return hours * 60


hours = int(input())
print(to_minutes(hours))


# Explanation
# Multiply the number of hours by 60 and return it to the caller.
