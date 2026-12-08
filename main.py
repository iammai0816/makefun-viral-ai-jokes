#!/usr/bin/env python3
"""Entry for the make.fun "Viral AI One-Line Jokes" bounty.

Writes one original one-line joke to /output/entry.txt and prints it.
"""

import os

JOKE = "My smart speaker heard me cry, played a sad song, then asked if I'd like to upgrade to premium feelings."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read-back verification: the written joke must match JOKE exactly
    # and stay inside the competition's 1-280 char gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == JOKE, "entry.txt does not match JOKE"
    assert 1 <= len(written) <= 280, "entry outside 1-280 char gate"
    print(JOKE)


if __name__ == "__main__":
    main()
