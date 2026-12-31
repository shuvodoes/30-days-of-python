"""Lesson 25: Error Handling (try, except, else, finally, raise)."""


def divide_bills(total, people):
    if people <= 0:
        raise ValueError("Number of people must be at least 1.")
    return total / people


def safe_divide_prompt():
    try:
        total = float(input("Total bill (BDT): "))
        people = int(input("Split between how many people? "))
        share = divide_bills(total, people)
    except ValueError as err:
        print(f"Input error: {err}")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    else:
        print(f"Each person pays: {share:.2f} BDT")
    finally:
        print("Calculation attempt finished.")


def main():
    safe_divide_prompt()


if __name__ == "__main__":
    main()
