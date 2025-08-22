import math

def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero!"
def mod(a, b):
    try:
        return a % b
    except ZeroDivisionError:
        return "Error: Modulo by zero!"
def power(a, b): return a ** b
def fact(n):
    try:
        if n < 0:
            return "Error: Factorial not defined for negative numbers!"
        return math.factorial(n)
    except Exception as e:
        return f"Error: {e}"

# --- Menu-driven calculator ---
while True:
    print("\nCustom Calculator")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (**)")
    print("7. Factorial (!)")
    print("8. Exit")

    choice = input("Enter your choice (1-8): ")

    if choice in ["1", "2", "3", "4", "5", "6"]:
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                print("Result:", add(a, b))
            elif choice == "2":
                print("Result:", sub(a, b))
            elif choice == "3":
                print("Result:", mul(a, b))
            elif choice == "4":
                print("Result:", div(a, b))
            elif choice == "5":
                print("Result:", mod(a, b))
            elif choice == "6":
                print("Result:", power(a, b))

        except ValueError:
            print("Error: Please enter valid numbers!")

    elif choice == "7":  
        try:
            n = int(input("Enter a number: "))
            print("Result:", fact(n))
        except ValueError:
            print("Error: Please enter a valid integer!")

    elif choice == "8":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice! Try again.")
