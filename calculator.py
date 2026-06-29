# Simple Calculator

print("===== Simple Calculator =====")

# Taking input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nChoose an operation")
print("A. Addition (+)")
print("B. Subtraction (-)")
print("C. Multiplication (*)")
print("D. Division (/)")

choice = input("Enter your choice (A/B/C/D): ")

# Performing calculation
if choice == "A":
    result = num1 + num2
    print(f"\nResult: {num1} + {num2} = {result}")

elif choice == "B":
    result = num1 - num2
    print(f"\nResult: {num1} - {num2} = {result}")

elif choice == "C":
    result = num1 * num2
    print(f"\nResult: {num1} * {num2} = {result}")

elif choice == "D":
    if num2 != 0:
        result = num1 / num2
        print(f"\nResult: {num1} / {num2} = {result}")
    else:
        print("\nError: Division by zero is not allowed.")

else:
    print("\nInvalid choice! Please select a valid operation.")