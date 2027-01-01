# Q3. Group Expenses from CSV
# Question
# Write a program that reads a CSV path. The header is category,amount and amounts are
# whole rupees. Print the sum for each category on a separate line, sorted alphabetically.
# Sample input
# CSV: category,amount
# food,80
# travel,70
# food,20
# Sample output
# food 100
# travel 70

import csv

path = input()
totals = {}
with open(path, newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        category = row["category"]
        amount = int(row["amount"])
        totals[category] = totals.get(category, 0) + amount

for category in sorted(totals):
    print(category, totals[category])


# Explanation
# Read each CSV row as a dictionary and add amounts to the matching category total.
