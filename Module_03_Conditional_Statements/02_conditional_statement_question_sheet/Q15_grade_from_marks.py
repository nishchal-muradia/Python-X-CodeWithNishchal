# Q15. Grade from Marks
# Question
# Use if-else. Print Grade A for marks of 90 to 100, B for 80 to 89, C for 70 to 79, D for
# 60 to 69, or F below 60.
# Sample input
# 82
# Sample output
# Grade B

try:
    marks = int(input())
except ValueError:
    print("Invalid input")
else:
    if marks < 0 or marks > 100:
        print("Invalid input")
    else:
        if marks >= 90:
            print("Grade A")
        else:
            if marks >= 80:
                print("Grade B")
            else:
                if marks >= 70:
                    print("Grade C")
                else:
                    if marks >= 60:
                        print("Grade D")
                    else:
                        print("Grade F")


# Explanation
# Once a cutoff fails, check the next lower cutoff.
