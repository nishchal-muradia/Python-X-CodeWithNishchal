# Q8. Factorial
# Question
# Write a program that reads a nonnegative integer and uses a loop to multiply the
# integers from 1 through that value. Print 1 for an input of 0.
# Sample input
# 5
# Sample output
# 120

number = int(input())
factorial = 1
for factor in range(1, number + 1):
    factorial *= factor
print(factorial)


# Explanation
# Start at 1 so the product also gives 1 when the loop has no iterations.
