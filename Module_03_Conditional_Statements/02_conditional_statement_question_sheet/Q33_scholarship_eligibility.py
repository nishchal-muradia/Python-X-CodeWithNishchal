# Q33. Scholarship Eligibility
# Question
# Use nested conditions. Read percentage and income on separate lines. If the percentage
# is at least 80, approve income below ₹400,000. Print Scholarship Approved, Income Too
# High, or Percentage Too Low.
# Sample input
# 85
# 350000
# Sample output
# Scholarship Approved

try:
    percentage = float(input())
    income = int(input())
except ValueError:
    print("Invalid input")
else:
    if not 0 <= percentage <= 100 or income < 0:
        print("Invalid input")
    else:
        if percentage >= 80:
            if income < 400000:
                print("Scholarship Approved")
            else:
                print("Income Too High")
        else:
            print("Percentage Too Low")


# Explanation
# The inner condition checks income only after the percentage qualifies.
