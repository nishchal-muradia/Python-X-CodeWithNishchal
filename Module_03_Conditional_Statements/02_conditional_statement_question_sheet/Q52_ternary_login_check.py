# Q52. Ternary Login Check
# Question
# Use a conditional expression. Print Login Allowed if both the username and password are
# nonempty, otherwise print Login Denied.
# Sample input
# rita
# pass123
# Sample output
# Login Allowed

username = input()
password = input()
allowed = username != "" and password != ""
print("Login Allowed" if allowed else "Login Denied")


# Explanation
# Two nonempty strings make the condition true.
