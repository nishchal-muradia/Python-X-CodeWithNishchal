# Q12. Voting Age
# Question
# Use if-else. Read an age. Print Eligible to vote for ages 18 or above, otherwise print
# Not eligible.
# Sample input
# 17
# Sample output
# Not eligible

try:
    age = int(input())
except ValueError:
    print("Invalid input")
else:
    if age < 0:
        print("Invalid input")
    else:
        if age >= 18:
            print("Eligible to vote")
        else:
            print("Not eligible")


# Explanation
# The cutoff includes an age of 18.
