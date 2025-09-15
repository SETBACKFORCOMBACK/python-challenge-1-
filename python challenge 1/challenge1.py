import math

# store last 5 operations
history = []

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "❌ Cannot divide by zero"
    return a / b

def power(a, b):
    return a ** b

def sqrt(a):
    return math.sqrt(a)

def show_history():
    if not history:
        print("No history yet.")
    else:
        print("\n📜 Last operations:")
        for h in history[-5:]:
            print(h)

while True:
    print("\n===== Calculator Menu =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Square Root")
    print("7. Show History")
    print("8. Exit")

    choice = input("Choose an option (1-8): ")

    try:
        if choice == '1':
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = add(a, b)
            print("✅ Result:", result)
            history.append(f"{a} + {b} = {result}")

        elif choice == '2':
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = subtract(a, b)
            print("✅ Result:", result)
            history.append(f"{a} - {b} = {result}")

        elif choice == '3':
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = multiply(a, b)
            print("✅ Result:", result)
            history.append(f"{a} * {b} = {result}")

        elif choice == '4':
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = divide(a, b)
            print("✅ Result:", result)
            history.append(f"{a} / {b} = {result}")

        elif choice == '5':
            a = float(input("Enter base: "))
            b = float(input("Enter exponent: "))
            result = power(a, b)
            print("✅ Result:", result)
            history.append(f"{a}^{b} = {result}")

        elif choice == '6':
            a = float(input("Enter number: "))
            result = sqrt(a)
            print("✅ Result:", result)
            history.append(f"√{a} = {result}")

        elif choice == '7':
            show_history()

        elif choice == '8':
            confirm = input("Are you sure you want to exit? (y/n): ").lower()
            if confirm == 'y':
                print("👋 Exiting Calculator. Goodbye!")
                break
            else:
                print("⚠️ Invalid choice, try again.")

    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")
