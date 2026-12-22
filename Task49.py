age = int(input("Enter age: "))
if age < 5:
    print("Ticket Price = Free")
elif age < 18:
    print("Ticket Price = Rs. 50")
elif age < 60:
    print("Ticket Price = Rs. 100")
else:
    print("Ticket Price = Rs. 50")