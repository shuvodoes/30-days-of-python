"""Lesson 26: List Comprehensions."""


def get_passing_scores(scores, cutoff=60):
    return [score for score in scores if score >= cutoff]


def clean_names(raw_names):
    return [name.strip().title() for name in raw_names if name.strip()]


def label_numbers(numbers):
    return ["even" if n % 2 == 0 else "odd" for n in numbers]


def main():
    # Basic transformation: squares of 1 to 6
    squares = [n * n for n in range(1, 7)]
    print("Squares:", squares)

    # Filtering with a condition
    exam_scores = [45, 78, 92, 59, 84, 60]
    passed = get_passing_scores(exam_scores)
    print("Passing scores:", passed)

    # Cleaning messy user input
    raw_students = ["  sadia ", "TANVIR", "", "  mim  ", "   "]
    print("Cleaned names:", clean_names(raw_students))

    # If/else inside a comprehension (placed before 'for')
    nums = [1, 2, 3, 4, 5, 6]
    print("Parity:", label_numbers(nums))

    # Quick dict & set comprehension bonus
    prices_bdt = [100, 250, 500]
    price_tags = {f"item_{i + 1}": f"{p} BDT" for i, p in enumerate(prices_bdt)}
    unique_lengths = {len(name) for name in clean_names(raw_students)}
    print("Price tags:", price_tags)
    print("Unique name lengths:", unique_lengths)


if __name__ == "__main__":
    main()
