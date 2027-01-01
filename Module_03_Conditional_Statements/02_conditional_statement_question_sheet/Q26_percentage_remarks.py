# Q26. Percentage Remarks
# Question
# Use an if-elif-else chain. Print Excellent, Very Good, Good or Average for percentage
# cutoffs of 90, 80, 70 or 60. Print Needs Improvement below 60.
# Sample input
# 85
# Sample output
# Very Good

try:
    percentage = float(input())
except ValueError:
    print("Invalid input")
else:
    if percentage < 0 or percentage > 100:
        print("Invalid input")
    else:
        if percentage >= 90:
            print('Excellent')
        elif percentage >= 80:
            print('Very Good')
        elif percentage >= 70:
            print('Good')
        elif percentage >= 60:
            print('Average')
        else:
            print('Needs Improvement')


# Explanation
# Check the percentage cutoffs from highest to lowest.
