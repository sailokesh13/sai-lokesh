total = int(input("Enter total working days: "))
present = int(input("Enter present days: "))
absent = total - present
percentage = present / total * 100
print("Present =", present)
print("Absent =", absent)
print("Attendance % =", percentage)