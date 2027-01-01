# Q20. Traffic Signal
# Question
# Use if-else. Read a signal color and vehicle type. An ambulance always goes. A normal
# vehicle stops on red, slows down on yellow, and goes on green.
# Sample input
# yellow
# normal
# Sample output
# Slow down

signal = input().strip().lower()
vehicle = input().strip().lower()
if signal not in ("red", "yellow", "green") or vehicle not in ("ambulance", "normal"):
    print("Invalid input")
else:
    if vehicle == "ambulance":
        print("Go")
    else:
        if signal == "red":
            print("Stop")
        else:
            if signal == "yellow":
                print("Slow down")
            else:
                print("Go")


# Explanation
# Handle the ambulance first, then use the signal to decide what a normal vehicle should
# do.
