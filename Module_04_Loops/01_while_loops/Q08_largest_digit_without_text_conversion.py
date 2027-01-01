# Q8. Largest Digit Without Text Conversion
# Question
# Write a program that reads a nonnegative integer. Use remainder and a while loop to find
# the highest digit. For input 0 print 0.
# Sample input
# 50682
# Sample output
# 8

number = int(input())
largest = 0
while number > 0:
    digit = number % 10
    if digit > largest:
        largest = digit
    number //= 10
print(largest)


# Explanation
# Examine one digit at a time and remember the highest digit seen.
