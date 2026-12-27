"""Random integers with random.randint()."""

import random


def main():
    # Single dice roll (both ends are inclusive)
    dice = random.randint(1, 6)
    print("Dice roll:", dice)

    # Collect 5 random scores
    scores = []
    for _ in range(5):
        scores.append(random.randint(50, 100))
    print("Random scores:", scores)

    # Quick number guessing game
    secret = random.randint(1, 10)
    attempts = 0

    while True:
        raw = input("Guess a number (1-10): ").strip()
        if not raw.isdigit():
            print("Enter a number.")
            continue

        guess = int(raw)
        attempts += 1

        if guess < secret:
            print("Too low.")
        elif guess > secret:
            print("Too high.")
        else:
            print(f"Got it in {attempts} tries!")
            break


if __name__ == "__main__":
    main()
