# Q23. Temperature Message
# Question
# Use an if-elif-else chain. Read a whole-number temperature. Print Freezing cold below 0,
# Very Cold through 10, Cold through 20, Pleasant through 30, Hot through 40, or Very Hot
# above 40.
# Sample input
# 24
# Sample output
# Pleasant

try:
    temperature = int(input())
except ValueError:
    print("Invalid input")
else:
    if temperature < 0:
        print('Freezing cold')
    elif temperature <= 10:
        print('Very Cold')
    elif temperature <= 20:
        print('Cold')
    elif temperature <= 30:
        print('Pleasant')
    elif temperature <= 40:
        print('Hot')
    else:
        print('Very Hot')


# Explanation
# Check the upper limits in increasing order.
