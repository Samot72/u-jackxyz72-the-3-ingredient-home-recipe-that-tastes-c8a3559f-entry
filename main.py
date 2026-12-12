import os

LINE = "Spaghetti, butter, lemon: boil in half the usual water, brown butter till hazelnut, toss glossy, finish zest + juice — tastes like a $28 trattoria plate."


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE.encode("utf-8")) <= 160, len(LINE.encode("utf-8"))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
