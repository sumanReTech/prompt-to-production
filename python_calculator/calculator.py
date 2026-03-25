"""
Simple Terminal-Based Calculator
Features: Addition, Subtraction, Multiplication, Division, Power, Modulus
Includes input validation and error handling for division by zero.
"""

def add(x, y):
    """Adds two numbers"""
    return x + y

def subtract(x, y):
    """Subtracts two numbers"""
    return x - y

def multiply(x, y):
    """Multiplies two numbers"""
    return x * y

def divide(x, y):
    """Divides two numbers. Handles division by zero."""
    if y == 0:
        return "Error! Division by zero."
    return x / y

def power(x, y):
    """Calculates x raised to the power of y"""
    return x ** y

def modulus(x, y):
    """Calculates the remainder of division"""
    if y == 0:
        return "Error! Modulus by zero."
    return x % y

def get_number(prompt):
    """Safely gets a number from the user with input validation"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def show_menu():
    """Displays the operation menu"""
    print("\n" + "="*30)
    print("   PYTHON CALCULATOR MENU")
    print("="*30)
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    print("6. Modulus (%)")
    print("7. Exit")
    print("="*30)

def main():
    """Main execution loop for the calculator"""
    while True:
        show_menu()
        choice = input("Select an operation (1-7): ")

        # Check if the user wants to exit
        if choice == '7':
            print("\nExiting calculator. Goodbye!")
            break

        # Check if selection is valid
        if choice in ('1', '2', '3', '4', '5', '6'):
            # Get numbers from user
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            # Perform the calculation based on choice
            if choice == '1':
                result = add(num1, num2)
                operation = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                operation = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                operation = "*"
            elif choice == '4':
                result = divide(num1, num2)
                operation = "/"
            elif choice == '5':
                result = power(num1, num2)
                operation = "^"
            elif choice == '6':
                result = modulus(num1, num2)
                operation = "%"

            # Display the result
            print(f"\n[Result] {num1} {operation} {num2} = {result}")
        else:
            print("Invalid selection! Please choose a number between 1 and 7.")

# Start the program
if __name__ == "__main__":
    main()
