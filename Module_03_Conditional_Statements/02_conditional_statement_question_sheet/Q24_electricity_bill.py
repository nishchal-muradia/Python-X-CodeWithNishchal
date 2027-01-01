# Q24. Electricity Bill
# Question
# Use an if-elif-else chain. Read electricity units. Use a per-unit rate of Rs. 1 through
# 100 units, Rs. 2 through 200, Rs. 3 through 300, or Rs. 5 above 300.
# Sample input
# 150
# Sample output
# 300

try:
    units = int(input())
except ValueError:
    print("Invalid input")
else:
    if units < 0:
        print("Invalid input")
    else:
        if units <= 100:
            rate = 1
        elif units <= 200:
            rate = 2
        elif units <= 300:
            rate = 3
        else:
            rate = 5
        print(units * rate)


# Explanation
# Find the rate for the input range and multiply it by the unit count.
