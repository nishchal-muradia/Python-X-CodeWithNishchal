# Q9. Add Numbers Until the Limit
# Question
# Write a program that reads a positive target. Add 1, then 2, then 3 and so on using a
# while loop, stopping when the running total is at least the target. Print the last
# number added and the total.
# Sample input
# 12
# Sample output
# Last: 5
# Total: 15

target = int(input())
total = 0
last = 0
while total < target:
    last += 1
    total += last
print("Last:", last)
print("Total:", total)


# Explanation
# Add the next integer while the total is below the target. The loop stops on the first
# total that reaches it.
