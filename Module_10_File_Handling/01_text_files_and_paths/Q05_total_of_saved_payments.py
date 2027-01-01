# Q5. Total of Saved Payments
# Question
# Write a program that reads the path of a text file with one payment per line. Ignore
# blank lines and surrounding spaces. Convert each payment to an integer and print the
# total. Assume nonblank lines contain valid integers.
# Sample input
# File contains "120\n\n80\n 50 \n"
# Sample output
# 250

path = input()
total = 0
with open(path, encoding="utf-8") as file:
    for line in file:
        payment = line.strip()
        if payment:
            total += int(payment)
print(total)


# Explanation
# Strip each line, skip empty ones, then convert the rest to integers.
