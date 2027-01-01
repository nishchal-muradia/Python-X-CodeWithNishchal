# Q29. Vehicle Speed
# Question
# Use an if-elif-else chain. Print Safe speed through 40, Drive carefully through 60,
# Over-speeding! Warning through 80, or Challan will be issued above 80.
# Sample input
# 81
# Sample output
# Challan will be issued

try:
    speed = int(input())
except ValueError:
    print("Invalid input")
else:
    if speed < 0:
        print("Invalid input")
    else:
        if speed <= 40:
            print('Safe speed')
        elif speed <= 60:
            print('Drive carefully')
        elif speed <= 80:
            print('Over-speeding! Warning')
        else:
            print('Challan will be issued')


# Explanation
# Each speed belongs to the first range that contains it.
