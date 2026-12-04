import os

LINE = "Sorry — I force-pushed my 'fix' at 2:47 AM because 3 green tests felt like proof; it locked out 4,000 users, so hold my badge while I revert it and unlock every account by hand."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
