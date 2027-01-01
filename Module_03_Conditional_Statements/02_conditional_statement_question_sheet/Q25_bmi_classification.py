# Q25. BMI Classification
# Question
# Use an if-elif-else chain. Print Underweight below BMI 18.5, Normal below 25, Overweight
# below 30, Obese Class I below 35, and Obese Class II otherwise.
# Sample input
# 24.9
# Sample output
# Normal

try:
    bmi = float(input())
except ValueError:
    print("Invalid input")
else:
    if bmi <= 0:
        print("Invalid input")
    else:
        if bmi < 18.5:
            print('Underweight')
        elif bmi < 25:
            print('Normal')
        elif bmi < 30:
            print('Overweight')
        elif bmi < 35:
            print('Obese Class I')
        else:
            print('Obese Class II')


# Explanation
# Use the next category boundary as an exclusive upper limit.
