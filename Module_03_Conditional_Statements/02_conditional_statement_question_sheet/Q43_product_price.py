# Q43. Product Price
# Question
# Use match-case. Read a product code and quantity on one line. Match codes 1 through 5 to
# unit prices 10, 20, 30, 40 and 50.
# Sample input
# 3 4
# Sample output
# 120

try:
    code, quantity = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    if quantity <= 0:
        print("Invalid input")
    else:
        rate = 0
        match code:
            case 1:
                rate = 10
            case 2:
                rate = 20
            case 3:
                rate = 30
            case 4:
                rate = 40
            case 5:
                rate = 50
            case _:
                print('Invalid input')
        if rate > 0:
            print(rate * quantity)


# Explanation
# Choose the predefined unit price, then multiply by the quantity.
