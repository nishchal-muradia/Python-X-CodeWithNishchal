# Q7. Validate Age
# Question
# Write a program with validate_age(age). Raise ValueError with Age must be at least 0 if
# the integer age is negative; otherwise return it. Catch the error in the caller and
# print the message. For valid input print Accepted and the returned age.
# Sample input
# -2
# Sample output
# Age must be at least 0

def validate_age(age):
    if age < 0:
        raise ValueError("Age must be at least 0")
    return age


try:
    age = validate_age(int(input()))
    print("Accepted", age)
except ValueError as error:
    print(error)


# Explanation
# The function raises the error. The caller prints the message or accepts the returned
# age.
