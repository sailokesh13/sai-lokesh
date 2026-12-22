n = int(input("How many products: "))
subtotal = 0
for i in range(n):
    price = float(input("Enter price: "))
    qty = int(input("Enter quantity: "))
    subtotal = subtotal + price * qty
if subtotal >= 1000:
    discount = subtotal * 10 / 100
else:
    discount = 0
final = subtotal - discount
print("Subtotal =", subtotal)
print("Discount =", discount)
print("Final Bill =", final)