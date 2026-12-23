"""Lesson 09: Simple Calculator & BMI Calculator."""


def calculator():
    print("\n--- Simple Calculator ---")
    num1 = float(input("First number: "))
    op = input("Operator (+, -, *, /): ").strip()
    num2 = float(input("Second number: "))

    if op == "+":
        print("Result:", num1 + num2)
    elif op == "-":
        print("Result:", num1 - num2)
    elif op == "*":
        print("Result:", num1 * num2)
    elif op == "/":
        if num2 == 0:
            print("Can't divide by zero.")
        else:
            print("Result:", num1 / num2)
    else:
        print("Unknown operator.")


def bmi_calculator():
    print("\n--- BMI Calculator ---")
    weight = float(input("Weight (kg): "))
    height = float(input("Height (m): "))

    if weight <= 0 or height <= 0:
        print("Weight and height must be positive.")
        return

    bmi = weight / (height * height)
    print(f"Your BMI is {bmi:.2f}")

    if bmi < 18.5:
        print("Underweight")
    elif bmi < 25:
        print("Normal")
    elif bmi < 30:
        print("Overweight")
    else:
        print("Obese")


def main():
    print("1. Simple Calculator")
    print("2. BMI Calculator")
    choice = input("Pick one (1 or 2): ").strip()

    if choice == "1":
        calculator()
    elif choice == "2":
        bmi_calculator()
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
