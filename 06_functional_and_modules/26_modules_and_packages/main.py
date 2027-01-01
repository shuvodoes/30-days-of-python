"""Lesson 26: Modules and Packages."""

from datetime import datetime
import math
import random


def pick_study_topic():
    topics = [
        "Linear Regression",
        "Decision Trees",
        "Feature Scaling",
        "Train-Test Split",
    ]
    return random.choice(topics)


def circle_area(radius):
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return math.pi * (radius ** 2)


def main():
    today = datetime.now().strftime("%Y-%m-%d")
    print(f"Date: {today}")

    topic = pick_study_topic()
    print(f"Today's ML review topic: {topic}")

    r = 5
    print(f"Area of circle (r={r}): {circle_area(r):.2f}")


if __name__ == "__main__":
    main()
