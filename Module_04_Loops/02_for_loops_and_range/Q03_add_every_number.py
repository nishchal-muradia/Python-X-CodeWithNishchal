# Q3. Add Every Number
# Question
# Write a program that reads a positive integer n. Use a for loop to add every integer
# from 1 through n. Print only the total.
# Sample input
# 5
# Sample output
# 15

limit = int(input())
total = 0
for number in range(1, limit + 1):
    total += number
print(total)


# Explanation
# Keep a running total and add the current number on every pass.
