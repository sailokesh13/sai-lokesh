print("Menu: 1. Biryani 200  2. Pizza 300  3. Burger 100")
total = 0
while True:
    choice = int(input("Enter item (0 to finish): "))
    if choice == 0:
        break
    qty = int(input("Enter qty: "))
    if choice == 1:
        total = total + 200 * qty
    elif choice == 2:
        total = total + 300 * qty
    elif choice == 3:
        total = total + 100 * qty
print("Final Bill =", total)