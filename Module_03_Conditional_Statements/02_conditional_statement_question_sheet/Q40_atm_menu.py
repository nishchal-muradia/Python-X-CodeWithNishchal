# Q40. ATM Menu
# Question
# Use match-case. Display Check Balance, Withdraw, Deposit, and Exit as options 1 to 4.
# Perform one selected operation. Start with a balance of 1000.
# Sample input
# 2
# 200
# Sample output
# 1. Check Balance
# 2. Withdraw
# 3. Deposit
# 4. Exit
# Balance: 800

print("1. Check Balance")
print("2. Withdraw")
print("3. Deposit")
print("4. Exit")
balance = 1000

try:
    choice = int(input())
except ValueError:
    print("Invalid input")
else:
    match choice:
        case 1:
            print("Balance:", balance)
        case 2:
            try:
                amount = int(input())
            except ValueError:
                print("Invalid input")
            else:
                if amount <= 0:
                    print("Invalid input")
                else:
                    if amount > balance:
                        print("Insufficient balance")
                    else:
                        balance -= amount
                        print("Balance:", balance)
        case 3:
            try:
                amount = int(input())
            except ValueError:
                print("Invalid input")
            else:
                if amount <= 0:
                    print("Invalid input")
                else:
                    balance += amount
                    print("Balance:", balance)
        case 4:
            print("Exit")
        case _:
            print('Invalid input')


# Explanation
# The chosen case reads an amount only for a withdrawal or deposit and checks it before
# changing the balance.
