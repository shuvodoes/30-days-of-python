"""Lesson 17: Sets and Tuples."""


def main():
    # Tuple: fixed order, allows duplicates, immutable
    coords = (23.8103, 90.4125)
    lat, lon = coords
    print("Dhaka coords:", lat, lon)

    # Set: unique items, no guaranteed order, mutable
    tags = {"python", "bangla", "beginner", "python"}
    tags.add("git")
    tags.discard("missing")  # safe remove (no error if absent)
    print("Tags:", tags)

    # Common use case: remove duplicates from a list, keep a tuple snapshot
    raw_ids = [101, 102, 101, 105, 102]
    unique_ids = tuple(sorted(set(raw_ids)))
    print("Unique IDs:", unique_ids)

    # Set operations
    completed = {"lists", "tuples", "loops"}
    required = {"lists", "tuples", "sets", "dicts"}

    print("Both:", completed & required)
    print("All:", completed | required)
    print("Missing:", required - completed)


if __name__ == "__main__":
    main()
