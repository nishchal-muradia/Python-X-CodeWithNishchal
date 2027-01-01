# Q7. Leap Year Check
# Question
# Use if statements. Read a positive year and print Leap Year only for leap years.
# Sample input
# 2024
# Sample output
# Leap Year

try:
    year = int(input())
except ValueError:
    print("Invalid input")
else:
    if year < 1:
        print("Invalid input")
    if year > 0 and (year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)):
        print("Leap Year")


# Explanation
# A year divisible by 400 is leap. Other leap years must be divisible by 4 and not by 100.
