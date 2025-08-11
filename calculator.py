# Simple Calculator - Performs all operations at once

# Ask for the first number
num1 = float(input("Enter the first number: "))

# Ask for the second number
num2 = float(input("Enter the second number: "))

print("\n--- Results ---")

# Addition
print(f"{num1} + {num2} = {num1 + num2}")

# Subtraction
print(f"{num1} - {num2} = {num1 - num2}")

# Multiplication
print(f"{num1} * {num2} = {num1 * num2}")

# Division (check for zero)
if num2 != 0:
    print(f"{num1} / {num2} = {num1 / num2}")
else:
    print("Division: Error - Cannot divide by zero.")

print("\nThis calculator performs all four operations at once.")
# End of calculator.py
print("Thank you for using the Simple Calculator!")