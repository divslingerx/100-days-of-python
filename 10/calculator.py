
import os


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculator():
    clear_screen()

    print("Welcome to the Calculator!")

    num1 = float(input("What's the first number?: "))

    while True:
        print("\nAvailable operations:")

        for symbol in operations:
            print(symbol)

        operation_symbol = input("Pick an operation: ")

        num2 = float(input("What's the next number?: "))

        calculation_function = operations[operation_symbol]
        answer = calculation_function(num1, num2)

        print(f"{num1} {operation_symbol} {num2} = {answer}")

        continue_calculating = input(
            f"Type 'y' to continue calculating with {answer}, "
            "or type 'n' to start a new calculation: "
        ).lower()

        if continue_calculating == "y":
            num1 = answer

        else:
            break


while True:
    calculator()

    restart = input(
        "Do you want to start a new calculation? (y/n): "
    ).lower()

    if restart != "y":
        print("Goodbye!")
        break
