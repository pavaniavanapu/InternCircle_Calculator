
# Arithmetic Calculator Function
def calculator():

    while True:
        print("\n--- Arithmetic Calculator ---")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Back to Main Menu")

        choice = input("Choose an operation: ")

        if choice == "5":
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice! Try again.")
            continue

        # Input validation
        while True:
            try:
                num1 = float(input("Enter first number: "))
                break
            except ValueError:
                print("Invalid input! Enter a number.")

        while True:
            try:
                num2 = float(input("Enter second number: "))
                break
            except ValueError:
                print("Invalid input! Enter a number.")

        if choice == "1":
            print("Result:", num1 + num2)

        elif choice == "2":
            print("Result:", num1 - num2)

        elif choice == "3":
            print("Result:", num1 * num2)

        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero!")
            else:
                print("Result:", num1 / num2)


# Unit Converter Function
def unit_converter():

    while True:
        print("\n--- Unit Converter ---")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Back to Main Menu")

        choice = input("Choose a conversion: ")

        if choice == "3":
            break

        if choice not in ["1", "2"]:
            print("Invalid choice! Try again.")
            continue

        # Input validation
        while True:
            try:
                value = float(input("Enter value: "))
                break
            except ValueError:
                print("Invalid input! Enter a number.")

        if choice == "1":
            miles = value * 0.621371
            print("Distance in Miles:", miles)

        elif choice == "2":
            fahrenheit = (value * 9/5) + 32
            print("Temperature in Fahrenheit:", fahrenheit)


# Main Menu
while True:

    print("\n===== MAIN MENU =====")
    print("1. Arithmetic Calculator")
    print("2. Unit Converter")
    print("3. Exit")

    main_choice = input("Enter your choice: ")

    if main_choice == "1":
        calculator()

    elif main_choice == "2":
        unit_converter()

    elif main_choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")
