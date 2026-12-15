import os

LINE = (
    "I deployed on Friday at 4:59, closed my laptop, and "
    "production immediately opened it again from the inside."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
