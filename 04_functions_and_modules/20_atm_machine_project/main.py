"""Lesson 21: ATM Machine Mini-Project."""

PIN = "1234"


def verify_pin(entered_pin):
    return entered_pin == PIN


def check_balance(balance):
    print(f"Current balance: {balance:.2f} BDT")


def deposit(balance, amount):
    if amount <= 0:
        print("Deposit amount must be greater than zero.")
        return balance
    balance += amount
    print(f"Deposited {amount:.2f} BDT.")
    return balance


def withdraw(balance, amount):
    if amount <= 0:
        print("Withdrawal amount must be greater than zero.")
        return balance
    if amount > balance:
        print("Insufficient balance.")
        return balance
    balance -= amount
    print(f"Please collect {amount:.2f} BDT.")
    return balance


def main():
    balance = 5000.0
    attempts = 0

    while attempts < 3:
        pin = input("Enter 4-digit PIN: ").strip()
        if verify_pin(pin):
            break
        attempts += 1
        print(f"Wrong PIN. Attempts left: {3 - attempts}")
    else:
        print("Card blocked after 3 failed attempts.")
        return

    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            check_balance(balance)
        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            balance = deposit(balance, amount)
        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))
            balance = withdraw(balance, amount)
        elif choice == "4":
            print("Thank you for using Nine AI Bank.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
