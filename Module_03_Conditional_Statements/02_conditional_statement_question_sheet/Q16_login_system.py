# Q16. Login System
# Question
# Use if-else. Read a username and password on separate lines. Approve only admin with
# password 1234.
# Sample input
# admin
# 1234
# Sample output
# Login successful

username = input()
password = input()
if username == "admin" and password == "1234":
    print("Login successful")
else:
    print("Invalid credentials")


# Explanation
# Both text values must match for the login to succeed.
