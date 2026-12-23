"""Lesson 11: For Loops."""


def main():
    # Looping over a list
    fruits = ["mango", "jackfruit", "banana", "lichi"]
    for fruit in fruits:
        print("Fruit:", fruit)

    # range() with start, stop, step
    print("\nEven numbers up to 10:")
    for i in range(2, 11, 2):
        print(i, end=" ")
    print()

    # Running total with enumerate
    scores = [78, 85, 92, 64]
    total = 0
    for idx, score in enumerate(scores, start=1):
        total += score
        print(f"Test {idx}: {score}")
    print("Average:", total / len(scores))


if __name__ == "__main__":
    main()
