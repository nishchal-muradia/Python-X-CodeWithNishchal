# Q9. Invoice Helpers
# Question
# Write a program with subtotal(price, quantity) and discounted(total, percent). Read a
# nonnegative price, nonnegative integer quantity and percentage from 0 through 100. Use
# both return values to print the final cost with two decimal places.
# Sample input
# 50 3 10
# Sample output
# 135.00

def subtotal(price, quantity):
    return price * quantity


def discounted(total, percent):
    return total - total * percent / 100


price, quantity, percent = input().split()
amount = subtotal(float(price), int(quantity))
final = discounted(amount, float(percent))
print(f"{final:.2f}")


# Explanation
# Calculate the subtotal once, then use it as the input to the discount function.
