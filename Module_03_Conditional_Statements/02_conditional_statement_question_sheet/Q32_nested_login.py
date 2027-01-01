# Q32. Nested Login
# Question
# Use nested conditions. First check for username admin. If correct, check for password
# 1234. Print Login Successful, Incorrect Password, or Username Not Found.
# Sample input
# admin
# 9999
# Sample output
# Incorrect Password

username = input()
password = input()
if username == "admin":
    if password == "1234":
        print("Login Successful")
    else:
        print("Incorrect Password")
else:
    print("Username Not Found")


# Explanation
# The password check only runs for the recognized username.
