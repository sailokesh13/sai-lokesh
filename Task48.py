income = float(input("Enter income: "))
if income <= 250000:
    print("Tax = 0")
elif income <= 500000:
    print("Tax =", income * 5 / 100)
elif income <= 1000000:
    print("Tax =", income * 10 / 100)
else:
    print("Tax =", income * 20 / 100)