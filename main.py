# One word.
import os

ENTRY = "mother"

assert 1 <= len(ENTRY) <= 280
assert len(ENTRY.split()) == 1
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
