# Q4. Keyword-Only Adjustment
# Question
# Define final_price(price, *, discount=0) to subtract the discount. Read both values.
# Print one result with the default and one with the discount passed by name.
# Sample input
# 120 20
# Sample output
# 120
# 100

def final_price(price, *, discount=0):
    return price - discount


price, discount = map(int, input().split())
print(final_price(price))
print(final_price(price, discount=discount))


# Explanation
# Parameters after the star must be given by name. The default discount is zero.
