# Q7. Write a Summary CSV
# Question
# Read an expenses CSV with category and amount columns. Sum the integer amounts by
# category and write a new CSV with columns category and total. Write one row per
# category, sorted by category.
# Sample input
# Input records: food=50, bus=20, food=30
# Sample output
# category,total
# bus,20
# food,80

import csv

source_path = input()
destination_path = input()
totals = {}
with open(source_path, newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        category = row["category"]
        totals[category] = totals.get(category, 0) + int(row["amount"])

with open(destination_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["category", "total"])
    for category in sorted(totals):
        writer.writerow([category, totals[category]])


# Explanation
# Read all amounts and group them by category. Then write the sorted totals to the output
# CSV.
