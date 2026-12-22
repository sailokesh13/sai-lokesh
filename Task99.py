score = 0
print("Q1. What is 2+2?")
ans = input("Answer: ")
if ans == "4":
    score = score + 1
print("Q2. Capital of India?")
ans = input("Answer: ")
if ans.lower() == "delhi":
    score = score + 1
print("Q3. Python is a programming language? (yes/no)")
ans = input("Answer: ")
if ans.lower() == "yes":
    score = score + 1
print("Final Score =", score, "/ 10")