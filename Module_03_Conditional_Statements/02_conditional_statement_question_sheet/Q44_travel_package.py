# Q44. Travel Package
# Question
# Use match-case. Match 1 to Goa at ₹15,000, 2 to Manali at ₹10,000, 3 to Kerala at
# ₹12,000, and 4 to Exit. For a destination, read the traveller count on the next line and
# apply 10% off the total for more than five.
# Sample input
# 2
# 6
# Sample output
# 54000.00

try:
    choice = int(input())
except ValueError:
    print("Invalid input")
else:
    rate = 0
    match choice:
        case 1:
            rate = 15000
        case 2:
            rate = 10000
        case 3:
            rate = 12000
        case 4:
            print("Exit")
        case _:
            print('Invalid input')
    if rate > 0:
        try:
            travellers = int(input())
        except ValueError:
            print("Invalid input")
        else:
            if travellers <= 0:
                print("Invalid input")
            else:
                total = rate * travellers
                if travellers > 5:
                    total *= 0.90
                print(f"{total:.2f}")


# Explanation
# Multiply the destination rate by the number of travellers, then apply the discount if
# the group is larger than five.
