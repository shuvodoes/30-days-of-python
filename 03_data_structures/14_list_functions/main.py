"""Lesson 14: List Functions and Methods."""


def main():
    nums = [40, 10, 30, 20]

    # Adding items
    nums.append(50)
    nums.insert(1, 15)
    print("After append & insert:", nums)

    # Removing items
    popped = nums.pop()
    nums.remove(15)
    print("Popped:", popped, "| Remaining:", nums)

    # Ordering and inspection
    nums.sort()
    print("Sorted:", nums)
    nums.reverse()
    print("Reversed:", nums)
    print("Length:", len(nums), "| Min:", min(nums), "| Max:", max(nums))

    # Safe copy before mutating
    backup = nums.copy()
    nums.clear()
    print("Cleared:", nums, "| Backup:", backup)


if __name__ == "__main__":
    main()
