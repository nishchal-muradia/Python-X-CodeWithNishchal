# Q12. Control Print Separators
# Question
# Write a program that reads three fields on separate lines. Use sep to display them as
# one slash-separated line. Use end to place an exclamation point directly after that
# output, without inserting an extra space.
# Sample input
# 05
# 01
# 2027
# Sample output
# 05/01/2027!

day = input()
month = input()
year = input()
print(day, month, year, sep="/", end="!\n")


# Explanation
# sep goes between the fields and end goes after the last field.
