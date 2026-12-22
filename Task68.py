a = int(input("Enter a: "))
b = int(input("Enter b: "))
for i in range(max(a, b), a * b + 1):
    if i % a == 0 and i % b == 0:
        print("LCM =", i)
        break