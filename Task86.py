m1 = int(input("Enter mark 1: "))
m2 = int(input("Enter mark 2: "))
m3 = int(input("Enter mark 3: "))
m4 = int(input("Enter mark 4: "))
m5 = int(input("Enter mark 5: "))
total = m1 + m2 + m3 + m4 + m5
avg = total / 5
if avg >= 90:
    grade = "A"
elif avg >= 75:
    grade = "B"
elif avg >= 60:
    grade = "C"
elif avg >= 35:
    grade = "D"
else:
    grade = "F"
result = "Pass" if avg >= 35 else "Fail"
print("Total =", total)
print("Average =", avg)
print("Grade =", grade)
print("Result =", result)