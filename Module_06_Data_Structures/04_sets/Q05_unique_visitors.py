# Q5. Unique Visitors
# Question
# Write a program that reads space-separated visitor IDs and prints how many distinct IDs
# appeared. Treat IDs as case-sensitive strings.
# Sample input
# A4 B1 A4 A5 B1
# Sample output
# 3

visitors = input().split()
print(len(set(visitors)))


# Explanation
# The set keeps each visitor ID only once.
