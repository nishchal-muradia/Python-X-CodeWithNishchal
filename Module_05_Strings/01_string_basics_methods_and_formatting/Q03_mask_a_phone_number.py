# Q3. Mask a Phone Number
# Question
# Write a program that reads a string of exactly ten digits. Replace the first six digits
# with asterisks and keep the last four. Treat the input as text so leading zeroes are
# allowed.
# Sample input
# 0123456789
# Sample output
# ******6789

phone = input()
print("******" + phone[-4:])


# Explanation
# Keep the last four characters with a slice and put six asterisks before them.
