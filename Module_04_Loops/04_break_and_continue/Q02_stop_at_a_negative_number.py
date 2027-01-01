# Q2. Stop at a Negative Number
# Question
# Write a program that reads a count and then that many integers on separate lines. Add
# only the values before the first negative number; use break at that number. Print the
# total.
# Sample input
# 5
# 4
# 0
# 7
# -1
# 100
# Sample output
# 11

count = int(input())
total = 0
for index in range(count):
    number = int(input())
    if number < 0:
        break
    total += number
print(total)


# Explanation
# Stop before adding the first negative value.
