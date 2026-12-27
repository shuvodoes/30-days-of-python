"""Lesson 16: To-Do List Project."""


def show_menu():
    print("\n--- To-Do List ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")


def view_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return

    for i, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{i}. [{status}] {task['title']}")


def main():
    tasks = []

    while True:
        show_menu()
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            title = input("Task name: ").strip()
            if not title:
                print("Task can't be empty.")
                continue
            tasks.append({"title": title, "done": False})
            print("Task added.")

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            view_tasks(tasks)
            if not tasks:
                continue

            raw = input("Task number to mark done: ").strip()
            if not raw.isdigit():
                print("Enter a valid number.")
                continue

            index = int(raw) - 1
            if 0 <= index < len(tasks):
                tasks[index]["done"] = True
                print("Marked as done.")
            else:
                print("Task number out of range.")

        elif choice == "4":
            view_tasks(tasks)
            if not tasks:
                continue

            raw = input("Task number to delete: ").strip()
            if not raw.isdigit():
                print("Enter a valid number.")
                continue

            index = int(raw) - 1
            if 0 <= index < len(tasks):
                removed = tasks.pop(index)
                print(f"Deleted: {removed['title']}")
            else:
                print("Task number out of range.")

        elif choice == "5":
            print("Bye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
