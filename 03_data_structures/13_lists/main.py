"""Lesson 13: Lists."""


def main():
    items = ["notebook", "pen", "eraser", "marker"]
    print("First item:", items[0])
    print("Last item:", items[-1])

    # Slicing
    print("First two:", items[:2])
    print("Middle slice:", items[1:3])

    # Updating and membership
    items[1] = "gel pen"
    print("Has marker?", "marker" in items)
    print("Updated list:", items)


if __name__ == "__main__":
    main()
