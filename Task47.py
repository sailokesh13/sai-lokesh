balance = 1000000000
amount = int(input("Enter amount to withdraw: "))
if amount <= balance:
    print("Withdrawal Successful")
    print("Remaining Balance =", balance - amount)
else:
    print("Insufficient Balance")