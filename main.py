import os

LINE = "2 AM, year nine: I've kept three wedding cakes and one divorce lasagna cold. Respect would keep too."


def main():
    # One line only, within the 139-character cap.
    assert "\n" not in LINE and len(LINE) <= 139
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
