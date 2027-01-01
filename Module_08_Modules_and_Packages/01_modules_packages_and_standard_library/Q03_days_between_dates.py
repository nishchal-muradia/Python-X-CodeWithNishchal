# Q3. Days Between Dates
# Question
# Write a program that reads two valid dates in YYYY-MM-DD format on separate lines. Use
# datetime.date to print the signed number of days from the first date to the second.
# Sample input
# 2024-02-28
# 2024-03-01
# Sample output
# 2

from datetime import date

first = date.fromisoformat(input())
second = date.fromisoformat(input())
difference = second - first
print(difference.days)


# Explanation
# Convert the strings to date objects and subtract the first date from the second.
