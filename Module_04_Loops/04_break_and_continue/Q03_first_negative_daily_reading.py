# Q3. First Negative Daily Reading
# Question
# Write a program that reads a nonempty line of integers. Use break to stop as soon as the
# first negative value is found. Print that value. If all values are nonnegative, print
# None.
# Sample input
# 8 3 0 -4 -10
# Sample output
# -4

readings = list(map(int, input().split()))
first_negative = None
for reading in readings:
    if reading < 0:
        first_negative = reading
        break
print(first_negative)


# Explanation
# Start with None and replace it only when a negative value is found.
