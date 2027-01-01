# Q10. Use a Module Alias
# Question
# Write a program that imports the statistics module with an alias. Read a nonempty line
# of integers and print its median to two decimal places through that alias.
# Sample input
# 8 2 3
# Sample output
# 3.00

import statistics as stats

numbers = list(map(int, input().split()))
print(f"{stats.median(numbers):.2f}")


# Explanation
# The as keyword gives the module a shorter name for this script.
