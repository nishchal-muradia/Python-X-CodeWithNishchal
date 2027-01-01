# Q6. Even or Odd
# Question
# Write a program that reads an integer. Use if-else to print Even if the number is
# divisible by 2 or Odd otherwise. Test zero and a negative value.
# Sample input
# -3
# Sample output
# Odd

number = int(input())
if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# Explanation
# A remainder of zero after division by 2 means even.
