# Q2. Voting Age and Citizenship
# Question
# Use if statements. Print Eligible to vote only for a citizen who is at least 18. Read
# yes or no for citizenship.
# Sample input
# 18
# yes
# Sample output
# Eligible to vote

try:
    age = int(input())
    citizen = input().strip().lower()
except ValueError:
    print("Invalid input")
else:
    if age < 0 or citizen not in ("yes", "no"):
        print("Invalid input")
    if age >= 18 and citizen == "yes":
        print("Eligible to vote")


# Explanation
# The second check requires both a valid voting age and a yes for citizenship.
