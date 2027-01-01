# Q6. Multiplication Table
# Question
# Write a program that reads an integer and prints its multiplication table from 1 through
# 10. Put one calculation per line in the format shown.
# Sample input
# 4
# Sample output
# First two lines: 4 × 1 = 4
# 4 × 2 = 8. Last line: 4 × 10 = 40

number = int(input())
for multiplier in range(1, 11):
    print(f"{number} × {multiplier} = {number * multiplier}")


# Explanation
# Loop through the ten multipliers and print one equation for each one.
