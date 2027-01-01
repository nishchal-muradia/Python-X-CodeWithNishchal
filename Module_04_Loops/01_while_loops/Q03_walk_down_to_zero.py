# Q3. Walk Down to Zero
# Question
# Write a program that reads a nonnegative integer. Use a while loop to print the
# countdown through 0 on one line. Print 0 once when the input is 0.
# Sample input
# 3
# Sample output
# 3 2 1 0

number = int(input())
values = []
while number >= 0:
    values.append(str(number))
    number -= 1
print(" ".join(values))


# Explanation
# Save the current number before decreasing it. The loop includes zero.
