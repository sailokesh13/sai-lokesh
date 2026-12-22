n = int(input("Enter number: "))
last = n % 10
first = n
while first >= 10:
    first = first // 10
    print("First Digit =", first)
    print("Last Digit =", last)