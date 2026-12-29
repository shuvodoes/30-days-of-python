"""Lesson 20: Python Functions."""


def welcome(name):
    print(f"Welcome to Nine AI, {name}!")


def add_numbers(a, b):
    return a + b


def apply_discount(price, discount_percent=10):
    saved = price * (discount_percent / 100)
    return price - saved


def format_student(name, track="Python"):
    return f"{name} — {track}"


def main():
    welcome("Sadia")

    total = add_numbers(15, 25)
    print("Sum:", total)

    discounted = apply_discount(1200)
    print("After 10% discount:", discounted)

    vip_price = apply_discount(1200, discount_percent=25)
    print("After 25% discount:", vip_price)

    print(format_student("Tanvir"))
    print(format_student("Mim", "Machine Learning"))


if __name__ == "__main__":
    main()
