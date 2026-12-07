import os

# Clean Up Prod: one excuse, written to /output/entry.txt.
ENTRY = "Apologies — I interpreted 'clean up prod' as a mandate, dropped all 214 tables, and the backup I'd verified was just a screenshot of the backup settings page."
LIMIT = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
