
# PROJECT 01: Interactive Calculator & Unit Converter

# Conversion factors
CONVERSIONS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Read a valid number from the user
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSIONS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSIONS["kg_to_pounds"]


# Currency conversion function
def currency_converter():
    amount = read_number("Enter amount: ")

    source = input("Enter source currency (example: USD): ").upper()
    target = input("Enter target currency (example: INR): ").upper()

    rate = read_number(
        "Enter exchange rate (target currency per 1 source unit): "
    )

    if rate <= 0:
        print("Exchange rate must be greater than zero.")
        return

    result = amount * rate

    print(f"{amount:.2f} {source} = {result:.2f} {target}")


# Unit conversion menu
def unit_converter():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Currency Converter")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            km = read_number("Enter kilometres: ")
            print("Miles:", round(km_to_miles(km), 2))

        elif choice == "2":
            celsius = read_number("Enter Celsius: ")
            print("Fahrenheit:",
                  round(celsius_to_fahrenheit(celsius), 2))

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", round(kg_to_pounds(kg), 2))

        elif choice == "4":
            currency_converter()

        elif choice == "5":
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


# Main program
def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "6":
            print("Thank you for using the calculator!")
            break

        elif choice in ("1", "2", "3", "4"):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                result = add(a, b)

            elif choice == "2":
                result = subtract(a, b)

            elif choice == "3":
                result = multiply(a, b)

            else:
                result = divide(a, b)

            print("Result:", result)

        elif choice == "5":
            unit_converter()

        else:
            print("Invalid choice! Please select 1 to 6.")


# Run the program
if __name__ == "__main__":
    main()
