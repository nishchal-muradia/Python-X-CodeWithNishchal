# Q1. Local Values
# Question
# Define next_count(count) to return its argument plus one. Read an integer into count.
# Print the value returned from the call, then print the original count.
# Sample input
# 8
# Sample output
# 9
# 8

def next_count(count):
    return count + 1


count = int(input())
print(next_count(count))
print(count)


# Explanation
# The function calculates a new value. The original count outside it stays the same.
