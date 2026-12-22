print("1. Rs. 199 - 1.5GB/day")
print("2. Rs. 299 - 2GB/day")
print("3. Rs. 499 - 3GB/day")
choice = int(input("Select plan: "))
if choice == 1:
    print("Amount = 199")
elif choice == 2:
    print("Amount = 299")
elif choice == 3:
    print("Amount = 499")
else:
    print("Invalid Plan")