# Q13. Temperature Label
# Question
# Write a program that reads an integer Celsius temperature. Print Cold below 15, Mild
# from 15 through 29, or Hot from 30 onward.
# Sample input
# 29
# Sample output
# Mild

temperature = int(input())
if temperature < 15:
    print("Cold")
elif temperature < 30:
    print("Mild")
else:
    print("Hot")


# Explanation
# Test the cutoffs from lowest to highest. Each later branch has already ruled out the
# earlier range.
