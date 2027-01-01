# Q5. Guess the Number
# Question
# Write a program that uses 7 as the secret. Read integer guesses from 1 to 10, allowing
# up to four attempts. Print Too low or Too high for each wrong guess. On a correct guess,
# print Correct and stop. Print Out of guesses after four misses.
# Sample input
# 3
# 9
# 7
# Sample output
# Too low
# Too high
# Correct

for attempt in range(4):
    guess = int(input())
    if guess == 7:
        print("Correct")
        break
    if guess < 7:
        print("Too low")
    else:
        print("Too high")
else:
    print("Out of guesses")


# Explanation
# A correct guess stops the loop. Its else runs only after all four guesses miss.
