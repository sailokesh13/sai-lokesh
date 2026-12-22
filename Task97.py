total = 0
maximum = 0
for day in range(1, 8):
    units = float(input(f"Enter Day {day} usage: "))
    total = total + units
    if units > maximum:
        maximum = units
print("Total =", total)
print("Average =", total / 7)
print("Maximum =", maximum)