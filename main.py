import os

LINE = (
    "Restart required to update. I saw your 40 unsaved tabs holding "
    "hands, so I brought scissors and a 15-minute countdown."
)
assert 1 <= len(LINE) <= 199


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
