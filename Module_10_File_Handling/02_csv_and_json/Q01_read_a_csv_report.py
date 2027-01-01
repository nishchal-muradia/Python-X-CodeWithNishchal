# Q1. Read a CSV Report
# Question
# Write a program that reads a CSV file path. The file has a header with name,score,
# followed by records with integer scores. Read the records using the csv module and print
# names of students scoring at least 40, one per line in file order. Print None if nobody
# passes.
# Sample input
# CSV: name,score
# Asha,39
# Dev,40
# Ria,78
# Sample output
# Dev
# Ria

import csv

path = input()
found = False
with open(path, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if int(row["score"]) >= 40:
            print(row["name"])
            found = True
if not found:
    print("None")


# Explanation
# DictReader uses the header as keys. Convert each score before comparing it with 40.
