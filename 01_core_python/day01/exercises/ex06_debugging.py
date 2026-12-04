# Bug 1: NameError
student_name = "Alice"
print(student_name)

# Bug 2: TypeError
age = int(input("Enter your age: "))
print(age + 1)

# Bug 3: ValueError
price = "19.99"
total = float(price) * 2
print(total)

# Bug 4: ZeroDivisionError
a = 10
b = 2
print(a / b)

# Bug 5: LogicError
correct = 90
total_samples = 100
accuracy = correct / total_samples
print(f"Accuracy: {accuracy:.2%}")

# Bug 6: SyntaxError
print("Debugging completed")
