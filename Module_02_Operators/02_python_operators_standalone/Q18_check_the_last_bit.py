# Q18. Check the Last Bit
# Question
# Write a program that reads a nonnegative integer. Use & with 1 to check the rightmost
# bit and print Even if it is 0, or Odd if it is 1.
# Sample input
# 13
# Sample output
# Odd

number = int(input())
if number & 1:
    print("Odd")
else:
    print("Even")


# Explanation
# AND with 1 keeps only the last bit. It is 0 for even numbers and 1 for odd numbers.
