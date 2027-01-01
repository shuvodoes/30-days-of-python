"""Lesson 27: Lambda, Map, and Filter."""


def main():
    # 1. lambda: short one-line functions for quick sorting or callbacks
    students = [
        {"name": "Sadia", "score": 88},
        {"name": "Tanvir", "score": 95},
        {"name": "Mim", "score": 79},
    ]
    by_score = sorted(students, key=lambda s: s["score"], reverse=True)
    print("Ranked by score:", [(s["name"], s["score"]) for s in by_score])

    # 2. map(): transform every item in an iterable
    prices_bdt = [100, 250, 400, 1200]
    with_vat = list(map(lambda p: round(p * 1.15, 2), prices_bdt))
    print("Prices with 15% VAT:", with_vat)

    # 3. filter(): keep only items that match a condition
    scores = [42, 67, 81, 55, 90, 60]
    passing = list(filter(lambda s: s >= 60, scores))
    print("Passing scores:", passing)

    # Combining filter + map on real data
    high_scorers_labels = list(
        map(
            lambda s: f"Distinction: {s}",
            filter(lambda s: s >= 80, scores),
        )
    )
    print("High scorers:", high_scorers_labels)


if __name__ == "__main__":
    main()
