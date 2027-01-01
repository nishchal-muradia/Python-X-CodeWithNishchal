# Q19. Group IDs by Score
# Question
# Write a program that reads a positive record count followed by student ID and score
# pairs. Build a dictionary from score to the list of IDs with that score. Print scores
# highest first and keep ID arrival order inside each list.
# Sample input
# 4
# S1 70
# S2 90
# S3 70
# S4 90
# Sample output
# 90 ['S2', 'S4']
# 70 ['S1', 'S3']

count = int(input())
groups = {}
for index in range(count):
    student_id, score_text = input().split()
    score = int(score_text)
    if score not in groups:
        groups[score] = []
    groups[score].append(student_id)
for score in sorted(groups, reverse=True):
    print(score, groups[score])


# Explanation
# Group by the integer score and sort those scores from highest to lowest.
