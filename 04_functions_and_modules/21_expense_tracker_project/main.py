"""Lesson 22: Expense Tracker Mini-Project."""


def add_expense(expenses):
    title = input("Expense name: ").strip()
    if not title:
        print("Name cannot be empty.")
        return

    category = input("Category (Food/Transport/Bills/Other): ").strip().title()
    if not category:
        category = "Other"

    try:
        amount = float(input("Amount (BDT): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    expenses.append({"title": title, "category": category, "amount": amount})
    print(f"Added: {title} ({category}) - {amount:.2f} BDT")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    for i, item in enumerate(expenses, start=1):
        print(
            f"{i}. {item['title']} | {item['category']} | {item['amount']:.2f} BDT"
        )


def show_summary(expenses):
    if not expenses:
        print("No expenses to summarize.")
        return

    total = sum(item["amount"] for item in expenses)
    by_category = {}

    for item in expenses:
        cat = item["category"]
        by_category[cat] = by_category.get(cat, 0) + item["amount"]

    print(f"\nTotal Spent: {total:.2f} BDT")
    print("By Category:")
    for cat, amount in by_category.items():
        print(f"  - {cat}: {amount:.2f} BDT")


def main():
    expenses = []

    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
