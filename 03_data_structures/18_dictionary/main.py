"""Lesson 18: Dictionaries."""


def main():
    student = {
        "name": "Rafi",
        "batch": 12,
        "skills": ["python", "git"],
    }

    print("Name:", student["name"])
    print("City:", student.get("city", "Dhaka"))

    # Add and update values
    student["city"] = "Dhaka"
    student["batch"] = 13
    student["skills"].append("sql")

    # Loop over key-value pairs
    for key, value in student.items():
        print(f"{key}: {value}")

    # Quick frequency counter
    words = ["py", "sql", "py", "git", "py", "sql"]
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1

    print("Counts:", counts)

    # Remove a key safely
    removed = student.pop("city", None)
    print("Removed city:", removed)


if __name__ == "__main__":
    main()
