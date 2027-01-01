# Q12. Sort Decimal Text as Numbers
# Question
# Write a program that reads a nonempty line of valid decimal strings. Use a sorting key
# to order them by numeric value and print the original text of each entry in order. Keep
# input order when values tie.
# Sample input
# 10.0 2.50 -1.0 2.5
# Sample output
# -1.0 2.50 2.5 10.0

from decimal import Decimal

values = input().split()
ordered = sorted(values, key=Decimal)
print(" ".join(ordered))


# Explanation
# Decimal supplies an exact numeric sort key while the sorted list keeps the original
# strings and their tie order.
