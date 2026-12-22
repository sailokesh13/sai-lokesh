balance = 0
while True:
    print("1. Add Money  2. Spend Money  3. Check Balance  4. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        amt = int(input("Enter amount: "))
        balance = balance + amt
    elif ch == 2:
        amt = int(input("Enter amount: "))
        if amt <= balance:
            balance = balance - amt
        else:
            print("Insufficient Balance")
    elif ch == 3:
        print("Balance =", balance)
    elif ch == 4:
        break
    else:
        print("Invalid Choice")