"""Lesson 23: File Handling (Read, Write, Append)."""

FILE_NAME = "notes.txt"


def write_note(text):
    """Overwrite the file with new text."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        file.write(text + "\n")
    print("Saved (overwrote old content).")


def append_note(text):
    """Add a new line to the end of the file."""
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(text + "\n")
    print("Note added.")


def read_notes():
    """Read and print everything inside the file."""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            content = file.read().strip()
    except FileNotFoundError:
        print("No notes file found yet.")
        return

    if not content:
        print("The file is empty.")
        return

    print("\n--- Your Notes ---")
    print(content)


def main():
    write_note("Day 23: Started learning Python file handling.")
    append_note("Using 'with open(...)' closes the file automatically.")
    append_note("Next step: save Expense Tracker data to a file.")

    read_notes()


if __name__ == "__main__":
    main()
