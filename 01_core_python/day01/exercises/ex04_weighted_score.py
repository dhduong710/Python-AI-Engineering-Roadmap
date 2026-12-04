ass = float(input("Assignment: "))
mid = float(input("Midterm: "))
final = float(input("Final exam: "))

score = ass * 0.2 + mid * 0.3 + final * 0.5
print(f"Final score: {score:.2f}")
print(f"Passed: {score >= 5}")
