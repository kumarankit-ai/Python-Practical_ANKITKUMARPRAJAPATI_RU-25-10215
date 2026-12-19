# Ankit Kumar Prajapati
# ERP - RU-25-10215

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, a, b=None):
    if choice == "1":
        return a + b
    elif choice == "2":
        return a - b
    elif choice == "3":
        return a * b
    elif choice == "4":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    elif choice == "5":
        return a ** b
    elif choice == "6":
        if a < 0:
            raise NegativeSqrtError("Square root of negative number is not allowed")
        return math.sqrt(a)
    elif choice == "7":
        if a <= 0:
            raise ValueError("Logarithm requires a positive number")
        return math.log(a)
    elif choice == "8":
        return math.sin(math.radians(a))
    elif choice == "9":
        return math.cos(math.radians(a))
    elif choice == "10":
        return math.tan(math.radians(a))
    else:
        raise ValueError("Invalid operation")

while True:
    print("\n--- Scientific Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Show History")
    print("12. Exit")

    choice = input("Enter choice: ")

    if choice == "12":
        print("Calculator Closed.")
        break

    if choice == "11":
        print("\nCalculation History:")
        for item in history:
            print(item)
        continue

    try:
        a = float(input("Enter first number: "))

        if choice in ["1", "2", "3", "4", "5"]:
            b = float(input("Enter second number: "))
            result = calculate(choice, a, b)
            operation = f"{a}, {b}"
        else:
            result = calculate(choice, a)
            operation = str(a)

    except (ValueError, ZeroDivisionError, NegativeSqrtError) as e:
        print("Error:", e)

    else:
        print("Result:", result)
        history.append(f"Operation {choice}: {operation} = {result}")

    finally:
        print("Calculation Process Completed.")