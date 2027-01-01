# Q48. Ternary Leap Year
# Question
# Use a conditional expression. Read a year and print Leap Year or Not a Leap Year.
# Sample input
# 2000
# Sample output
# Leap Year

try:
    year = int(input())
except ValueError:
    print("Invalid input")
else:
    if year < 1:
        print("Invalid input")
    else:
        is_leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
        print("Leap Year" if is_leap else "Not a Leap Year")


# Explanation
# Compute the leap-year condition, then use it to choose the label.
