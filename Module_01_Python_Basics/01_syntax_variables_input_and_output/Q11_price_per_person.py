# Q11. Price per Person
# Question
# Write a program that reads a bill amount and a positive number of people. Divide the
# bill equally and display the amount per person to two decimal places.
# Sample input
# 499 4
# Sample output
# Rs. 124.75

amount, people = input().split()
share = float(amount) / int(people)
print(f"Rs. {share:.2f}")


# Explanation
# Divide the full amount by the number of people and format the result to two decimal
# places.
