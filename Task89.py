balance = 5000
while True:
    print("1. Balance  2. Deposit  3. Withdraw  4. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        print("Balance =", balance)
    elif choice == 2:
        amt = int(input("Enter deposit amount: "))
        balance = balance + amt
        print("Deposited. Balance =", balance)
    elif choice == 3:
        amt = int(input("Enter withdraw amount: "))
        if amt <= balance:
            balance = balance - amt
            print("Withdrawn. Balance =", balance)
        else:
            print("Insufficient Balance")
    elif choice == 4:
        print("Thank You")
        break
    else:
        print("Invalid Choice")