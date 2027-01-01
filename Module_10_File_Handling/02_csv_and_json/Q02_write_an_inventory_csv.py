# Q2. Write an Inventory CSV
# Question
# Write a program that reads an output path and a count, then reads one item name and one
# integer quantity on separate lines per record. Use the csv module to write item,quantity
# and each row. Item names may contain commas.
# Sample input
# stock.csv
# 2
# Pen, blue
# 5
# Notebook
# 8
# Sample output
# CSV: item,quantity
# "Pen, blue",5
# Notebook,8

import csv

path = input()
count = int(input())
with open(path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["item", "quantity"])
    for index in range(count):
        item = input()
        quantity = int(input())
        writer.writerow([item, quantity])


# Explanation
# The CSV writer adds the quotes needed when an item name contains a comma.
