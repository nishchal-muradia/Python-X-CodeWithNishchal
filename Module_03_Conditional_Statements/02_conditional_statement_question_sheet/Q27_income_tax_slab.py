# Q27. Income Tax Slab
# Question
# Use an if-elif-else chain. Print No tax through Rs. 250,000, 5% tax through Rs. 500,000,
# 20% tax through Rs. 1,000,000, or 30% tax above that.
# Sample input
# 500000
# Sample output
# 5% tax

try:
    income = int(input())
except ValueError:
    print("Invalid input")
else:
    if income < 0:
        print("Invalid input")
    else:
        if income <= 250000:
            print('No tax')
        elif income <= 500000:
            print('5% tax')
        elif income <= 1000000:
            print('20% tax')
        else:
            print('30% tax')


# Explanation
# Check each slab upper limit in order and print the label for the first match.
