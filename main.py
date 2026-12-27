import os

LINE = (
    "I'm not slow on Monday; I'm exact: one drip for each of the three "
    "days Friday's grounds spent becoming archaeology."
)

def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
