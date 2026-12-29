"""Variant 2 one-sentence excuse from the keys themselves.

Variant 2 lets the keys plead for one quiet minute away from pocket lint, loose change, and an unused gym card.
"""

import os

ENTRY = 'We only slipped inside for one quiet minute away from your pocket lint, loose change, and that gym card you never use, and then the latch clicked like it had been planning this all week.'


def main():
    assert ENTRY.endswith("."), "entry must end with a period"
    assert not any(c in ENTRY[:-1] for c in ".!?"), "entry must be one sentence"
    assert len(ENTRY) < 280, "entry must be under 280 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
