# Q5. Second Largest Distinct Value
# Question
# Write a program that reads a list of integers and prints its second-largest distinct
# value. If fewer than two distinct values exist, print Not enough values.
# Sample input
# 8 8 3 5
# Sample output
# 5

numbers = list(map(int, input().split()))
distinct = sorted(set(numbers))
if len(distinct) < 2:
    print("Not enough values")
else:
    print(distinct[-2])


# Explanation
# Remove duplicates with a set. In ascending order the second-largest value is at index
# -2.
