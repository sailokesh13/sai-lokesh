amount = float(input("Enter order amount: "))
if amount >= 1000:
    discount = amount * 20 / 100
elif amount >= 500:
    discount = amount * 10 / 100
else:
    discount = 0
final = amount - discount
print("Discount =", discount)
print("Final Bill =", final)