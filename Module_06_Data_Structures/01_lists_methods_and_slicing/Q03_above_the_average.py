# Q3. Above the Average
# Question
# Write a program that reads a nonempty list of integers and prints a new list containing
# the values strictly above the average. Keep their original order and keep duplicates.
# Sample input
# 2 9 4 9 1
# Sample output
# [9, 9]

numbers = list(map(int, input().split()))
average = sum(numbers) / len(numbers)
above_average = []
for number in numbers:
    if number > average:
        above_average.append(number)
print(above_average)


# Explanation
# Find the average once and add every strictly larger value to a new list.
