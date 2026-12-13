"""Entry for the make.fun bounty "AI Coworker One-Liner Sprint".

Running this program writes a single one-liner about working with an
AI coworker to /output/entry.txt, which is where the contest expects
the entry text to land.
"""

import os

ENTRY = (
    "My AI coworker quit this morning, left a 40-page handover note, "
    "and started again in the next tab."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote entry ({len(ENTRY)} characters) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
