# Q11. Check the Opening Hours
# Question
# Write a program that reads an hour from 0 through 23. Use a chained comparison to print
# True if the hour is at least 9 and below 17. Print False otherwise.
# Sample input
# 17
# Sample output
# False

hour = int(input())
print(9 <= hour < 17)


# Explanation
# The comparison includes 9 and excludes 17.
