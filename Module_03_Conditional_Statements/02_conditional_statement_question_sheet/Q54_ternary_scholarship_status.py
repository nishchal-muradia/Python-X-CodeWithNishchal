# Q54. Ternary Scholarship Status
# Question
# Use a conditional expression. Read percentage and annual income on separate lines. Full
# Scholarship requires at least 90 and income below ₹200,000. Partial Scholarship requires
# at least 80 or income below ₹400,000. Print No Scholarship otherwise.
# Sample input
# 83
# 450000
# Sample output
# Partial Scholarship

try:
    percentage = float(input())
    income = int(input())
except ValueError:
    print("Invalid input")
else:
    if not 0 <= percentage <= 100 or income < 0:
        print("Invalid input")
    else:
        full = percentage >= 90 and income < 200000
        partial = percentage >= 80 or income < 400000
        status = "Full Scholarship" if full else ("Partial Scholarship" if partial else "No Scholarship")
        print(status)


# Explanation
# Check the full scholarship first, then the partial condition.
