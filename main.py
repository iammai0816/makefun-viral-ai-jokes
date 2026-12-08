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
    print(JOKE)


if __name__ == "__main__":
    main()
