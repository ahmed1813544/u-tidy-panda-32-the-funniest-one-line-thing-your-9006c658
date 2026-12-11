import os

LINE = "I survived 47 Chrome tabs, soup in my keyboard, and your uncle's USB — and I die updating at 1%? Fan's screaming."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
