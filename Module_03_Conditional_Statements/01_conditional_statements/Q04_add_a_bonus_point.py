# Q4. Add a Bonus Point
# Question
# Write a program that reads an integer score from 0 to 100. Use one if to add 5 points
# when the original score is below 40. Always print the final score.
# Sample input
# 38
# Sample output
# 43

score = int(input())
if score < 40:
    score += 5
print(score)


# Explanation
# Add the bonus only below 40. Printing outside the if shows the final score either way.
