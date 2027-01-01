# Q4. Three PIN Attempts
# Question
# Write a program that accepts up to three attempts to enter the fixed code 0427. Treat
# attempts as text. Stop early on a match and print Unlocked. Print Locked only if every
# attempt fails.
# Sample input
# 427
# 0427
# Sample output
# Unlocked

for attempt in range(3):
    pin = input()
    if pin == "0427":
        print("Unlocked")
        break
else:
    print("Locked")


# Explanation
# A correct PIN breaks the loop. The for loop's else runs only if no attempt succeeds.
