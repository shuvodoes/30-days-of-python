"""Lesson 12: Nested Loops and Patterns."""


def multiplication_table(limit=5):
    for row in range(1, limit + 1):
        for col in range(1, limit + 1):
            print(f"{row * col:3d}", end=" ")
        print()


def star_triangle(rows=5):
    for i in range(1, rows + 1):
        print("*" * i)


def main():
    print("Multiplication table (1-5):")
    multiplication_table(5)

    print("\nRight triangle:")
    star_triangle(5)


if __name__ == "__main__":
    main()
