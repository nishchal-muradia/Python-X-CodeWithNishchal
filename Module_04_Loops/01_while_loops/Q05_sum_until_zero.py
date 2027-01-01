# Q5. Sum Until Zero
# Question
# Write a program that reads one integer per line until a 0 appears. Print the sum of the
# values entered before the 0. If the first input is 0, print 0. Assume the input ends
# with 0.
# Sample input
# 7
# -2
# 4
# 0
# Sample output
# 9

total = 0
number = int(input())
while number != 0:
    total += number
    number = int(input())
print(total)


# Explanation
# Read the next number after adding the current one. A zero ends the loop.
