# Q1. Coupon Counts
# Question
# Write a program that reads a line of coupon codes and then a query code. Use Counter to
# display the count for the query, even when it is absent.
# Sample input
# SAVE NEW SAVE
# VIP
# Sample output
# 0

from collections import Counter

codes = input().split()
query = input()
counts = Counter(codes)
print(counts[query])


# Explanation
# Counter counts the codes and reports zero for a missing code.
