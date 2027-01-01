# Q10. Logical Eligibility
# Question
# Write a program that reads an age and a yes/no membership answer on separate lines.
# Print Eligible only for members aged 18 or older. Print Not eligible in all other cases.
# Sample input
# 20
# no
# Sample output
# Not eligible

age = int(input())
member = input()
if age >= 18 and member == "yes":
    print("Eligible")
else:
    print("Not eligible")


# Explanation
# The and condition requires the age check and the membership check to pass together.
