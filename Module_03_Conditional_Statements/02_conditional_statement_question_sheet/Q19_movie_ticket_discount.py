# Q19. Movie Ticket Discount
# Question
# Use if-else. Read age, weekday and base ticket price on separate lines. Apply 50% off
# below age 12 or above 60, or 30% off on Wednesday. Choose the better discount when both
# apply.
# Sample input
# 10
# Wednesday
# 200
# Sample output
# 100.00

try:
    age = int(input())
    day = input().strip().lower()
    price = float(input())
except ValueError:
    print("Invalid input")
else:
    if age < 0 or not (day in ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")) or price < 0:
        print("Invalid input")
    else:
        if age < 12 or age > 60:
            final_price = price * 0.50
        else:
            if day == "wednesday":
                final_price = price * 0.70
            else:
                final_price = price
        print(f"{final_price:.2f}")


# Explanation
# Check the larger discount first so a customer receives only the better one.
