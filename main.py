import os

LINE = (
    "In 2030, Grandma's smart fridge will order oat milk, her watch "
    "will applaud 400 steps, and she'll still hide the good biscuits from both."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
