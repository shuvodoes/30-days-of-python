"""Lesson 10: While Loops."""


def main():
    # Basic countdown
    count = 5
    while count > 0:
        print(count)
        count -= 1
    print("Go!")

    # Skip a number, stop early on a sentinel
    n = 0
    while n < 10:
        n += 1
        if n == 4:
            continue
        if n == 8:
            break
        print("n =", n)

    # Simple password retry (up to 3 tries)
    secret = "python123"
    tries = 0
    while tries < 3:
        guess = input("Password: ").strip()
        if guess == secret:
            print("Access granted.")
            break
        tries += 1
        print("Wrong password.")
    else:
        print("Too many attempts.")


if __name__ == "__main__":
    main()
