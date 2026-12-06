import os

ENTRY = "Apologies — I interpreted 'clean up prod' as a mandate, dropped all 214 tables, and the backup I'd verified was just a screenshot of the backup settings page."

assert len(ENTRY) <= 280, len(ENTRY)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
