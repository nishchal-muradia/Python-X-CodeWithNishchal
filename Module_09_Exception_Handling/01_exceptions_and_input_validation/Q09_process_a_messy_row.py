# Q9. Process a Messy Row
# Question
# Write a program that reads space-separated tokens of mixed text and numbers. Try
# converting each token to an integer. Print the sum of successful conversions and the
# count of rejected tokens.
# Sample input
# 7 N/A -2 3.5 10
# Sample output
# Sum: 15
# Rejected: 2

tokens = input().split()
total = 0
rejected = 0
for token in tokens:
    try:
        total += int(token)
    except ValueError:
        rejected += 1
print("Sum:", total)
print("Rejected:", rejected)


# Explanation
# Handle errors one token at a time so a bad token does not prevent checking the next one.
