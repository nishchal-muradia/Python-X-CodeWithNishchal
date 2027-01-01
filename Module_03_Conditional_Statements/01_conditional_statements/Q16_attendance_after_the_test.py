# Q16. Attendance After the Test
# Question
# Write a program that reads a test score and an attendance percentage. Print Test failed
# below 50. Inside the passing branch, print Admitted for at least 75 percent attendance
# or Attendance too low otherwise.
# Sample input
# 71 74
# Sample output
# Attendance too low

score_text, attendance_text = input().split()
score = int(score_text)
attendance = int(attendance_text)
if score < 50:
    print("Test failed")
else:
    if attendance >= 75:
        print("Admitted")
    else:
        print("Attendance too low")


# Explanation
# Check attendance inside the branch for students who passed the test.
