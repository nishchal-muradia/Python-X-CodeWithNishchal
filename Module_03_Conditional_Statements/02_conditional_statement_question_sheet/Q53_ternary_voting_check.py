# Q53. Ternary Voting Check
# Question
# Use a conditional expression. Read age and citizenship as yes or no. Print Eligible only
# for citizens of age 18 or above.
# Sample input
# 19
# yes
# Sample output
# Eligible

try:
    age = int(input())
    citizen = input().strip().lower()
except ValueError:
    print("Invalid input")
else:
    if age < 0 or citizen not in ("yes", "no"):
        print("Invalid input")
    else:
        eligible = age >= 18 and citizen == "yes"
        print("Eligible" if eligible else "Not Eligible")


# Explanation
# Both conditions must be true for the expression to choose Eligible.
