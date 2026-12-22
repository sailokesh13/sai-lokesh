name = input("Enter employee name: ")
attendance = float(input("Enter attendance %: "))
task = float(input("Enter task completion %: "))
score = float(input("Enter performance score (0-100): "))
avg = (attendance + task + score) / 3
if avg >= 90:
    grade = "Excellent"
elif avg >= 75:
    grade = "Good"
elif avg >= 50:
    grade = "Average"
else:
    grade = "Poor"
print("Name:", name)
print("Average:", avg)
print("Performance:", grade)