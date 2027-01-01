# Q15. Expense Totals
# Question
# Write a program that reads a positive transaction count followed by that many lines of
# category and integer amount. Add amounts by category and print the category totals in
# alphabetical order.
# Sample input
# 4
# food 80
# travel 50
# food 20
# books 100
# Sample output
# books 100
# food 100
# travel 50

count = int(input())
totals = {}
for index in range(count):
    category, amount = input().split()
    totals[category] = totals.get(category, 0) + int(amount)
for category in sorted(totals):
    print(category, totals[category])


# Explanation
# Add each amount to the running total for its category.
