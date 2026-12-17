import os

LINE = (
    "That's the 4th visit since 2 a.m. — the leftover rice hasn't changed, "
    "but I have: I'm now telling the family group chat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
