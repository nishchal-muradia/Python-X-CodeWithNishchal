# Q30. Water Charge
# Question
# Use an if-elif-else chain. Read liters and print ₹10 through 30 liters, ₹20 through 100,
# ₹40 through 200, or ₹70 above 200.
# Sample input
# 80
# Sample output
# ₹20

try:
    liters = int(input())
except ValueError:
    print("Invalid input")
else:
    if liters < 0:
        print("Invalid input")
    else:
        if liters <= 30:
            print('₹10')
        elif liters <= 100:
            print('₹20')
        elif liters <= 200:
            print('₹40')
        else:
            print('₹70')


# Explanation
# Print the fixed charge for the first matching usage range.
