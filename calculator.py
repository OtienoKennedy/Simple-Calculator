# Simple Calculator Program with Menu and Loop

while True:
    print("\n=== Simple Calculator ===")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Quit")

    choice = input("Choose an operation (1-5): ")

    if choice == "5":
        print("Goodbye! 👋")
        break

    # Ask the user for two numbers (only if not quitting)
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("⚠️ Invalid input! Please enter numbers only.")
        continue

    # Perform the chosen operation
    if choice == "1":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif choice == "2":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif choice == "3":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif choice == "4":
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("⚠️ Error: Division by zero is not allowed!")
    else:
        print("⚠️ Invalid choice. Please select 1-5.")

    print("-" * 40)  # Separator for readability
