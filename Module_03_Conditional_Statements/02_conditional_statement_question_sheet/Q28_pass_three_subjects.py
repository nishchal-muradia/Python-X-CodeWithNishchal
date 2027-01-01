# Q28. Pass Three Subjects
# Question
# Use an if-elif-else chain. Read three marks on one line. Print Pass if each is at least
# 40 and the average is at least 50, Fail in that subject if any is below 40, or Fail due
# to low average otherwise.
# Sample input
# 40 45 50
# Sample output
# Fail due to low average

try:
    first, second, third = map(int, input().split())
except ValueError:
    print("Invalid input")
else:
    if not (0 <= first <= 100 and 0 <= second <= 100 and 0 <= third <= 100):
        print("Invalid input")
    else:
        lowest = min(first, second, third)
        average = (first + second + third) / 3
        if lowest >= 40 and average >= 50:
            print("Pass")
        elif lowest < 40:
            print("Fail in that subject")
        else:
            print("Fail due to low average")


# Explanation
# Check the individual marks and the overall average separately.
