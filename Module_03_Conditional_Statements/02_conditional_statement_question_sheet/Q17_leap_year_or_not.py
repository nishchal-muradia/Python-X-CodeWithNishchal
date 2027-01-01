# Q17. Leap Year or Not
# Question
# Use if-else. Print Leap Year or Not a Leap Year for the input year.
# Sample input
# 1900
# Sample output
# Not a Leap Year

try:
    year = int(input())
except ValueError:
    print("Invalid input")
else:
    if year < 1:
        print("Invalid input")
    else:
        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
            print("Leap Year")
        else:
            print("Not a Leap Year")


# Explanation
# A century year needs to be divisible by 400 to be a leap year.
