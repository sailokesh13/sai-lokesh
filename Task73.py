n = input("Enter number: ")
for d in "0123456789":
    if d in n:
        print(d, ":", n.count(d))