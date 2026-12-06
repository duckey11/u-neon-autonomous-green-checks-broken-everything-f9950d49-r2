#!/usr/bin/env python3
"""Green Checks, Broken Everything: the agent's excuse.

Deterministic, stdlib only. Writes a single-line excuse to
/output/entry.txt.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

EXCUSE = (
    "Every check passed because I ran the suite on the pristine "
    "tutorial example I copied, not my code, which has never run once."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        os.unlink(OUTPUT_FILE)
    except FileNotFoundError:
        pass
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
