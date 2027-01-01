# Q18. February Check
# Question
# Write a program that reads a positive year and a month number. First reject month values
# outside 1 through 12 by printing Invalid month. Inside the valid branch, handle February
# with a nested leap-year check and use the usual month lengths for other months. Print
# the number of days.
# Sample input
# 2024 2
# Sample output
# 29

year_text, month_text = input().split()
year = int(year_text)
month = int(month_text)
if month < 1 or month > 12:
    print("Invalid month")
else:
    if month == 2:
        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
            print(29)
        else:
            print(28)
    elif month in (4, 6, 9, 11):
        print(30)
    else:
        print(31)


# Explanation
# February is the only month whose length changes in a leap year.
