# Q6. Mean and Median
# Question
# Write a program that reads at least one space-separated integer. Use the statistics
# module to calculate the mean and median. Print each to two decimal places on its own
# labeled line.
# Sample input
# 1 3 8 12
# Sample output
# Mean: 6.00
# Median: 5.50

import statistics

numbers = list(map(int, input().split()))
print(f"Mean: {statistics.mean(numbers):.2f}")
print(f"Median: {statistics.median(numbers):.2f}")


# Explanation
# mean averages all the numbers. median finds the middle value of the ordered data.
