# Q15. Parcel Size
# Question
# Write a program that reads a positive parcel weight in whole kilograms. Print Small for
# 1 through 2, Medium for 3 through 10, Large for 11 through 20, or Rejected above 20.
# Sample input
# 20
# Sample output
# Large

weight = int(input())
if weight <= 2:
    print("Small")
elif weight <= 10:
    print("Medium")
elif weight <= 20:
    print("Large")
else:
    print("Rejected")


# Explanation
# Each branch handles the first weight limit the parcel fits.
