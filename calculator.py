"""A simple calculator for four basic arithmetic operations."""


def calculate(first, operator, second):
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ValueError("Cannot divide by zero.")
        return first / second
    raise ValueError("Choose +, -, *, or /.")


def main():
    print("Simple Python Calculator")
    try:
        first = float(input("Enter the first number: "))
        operator = input("Enter an operator (+, -, *, /): ").strip()
        second = float(input("Enter the second number: "))
        print("Result:", calculate(first, operator, second))
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
