# Q31. Nested Voting Check
# Question
# Use nested conditions. Read age and yes or no for citizenship. First check the age, then
# check citizenship for adults.
# Sample input
# 20
# no
# Sample output
# Not eligible

try:
    age = int(input())
    citizen = input().strip().lower()
except ValueError:
    print("Invalid input")
else:
    if age < 0 or citizen not in ("yes", "no"):
        print("Invalid input")
    else:
        if age >= 18:
            if citizen == "yes":
                print("Eligible to vote")
            else:
                print("Not eligible")
        else:
            print("Not eligible")


# Explanation
# Only an adult who answers yes to citizenship is eligible.
