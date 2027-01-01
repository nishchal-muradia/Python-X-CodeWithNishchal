# Q9. Running Late
# Question
# Write a program that reads a nonnegative number of minutes and prints how many hours the
# duration represents as a decimal, to two decimal places.
# Sample input
# 90
# Sample output
# 1.50 hours

minutes = int(input())
print(f"{minutes / 60:.2f} hours")


# Explanation
# There are 60 minutes in one hour, so divide by 60.
