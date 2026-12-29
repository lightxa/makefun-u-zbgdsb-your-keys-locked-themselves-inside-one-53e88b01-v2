"""Write the locked keys excuse entry for variant 2."""

import os

ENTRY = (
    "We only slipped inside for one quiet minute away from your pocket lint, "
    "loose change, and that gym card you never use, and then the latch clicked "
    "like it had been planning this all week."
)


OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def main():
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1
    assert len(ENTRY) < 280
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open(FALLBACK_PATH, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
