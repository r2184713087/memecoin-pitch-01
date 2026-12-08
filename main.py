#!/usr/bin/env python3
"""One-Line Memecoin Pitch - written to /output/entry.txt.

The entry is a single fixed string, written from scratch for this bounty:
an invented memecoin, SnoreCoin ($SNORE), pitched with a straight face.
No such coin exists and none is bought, sold or promoted. The pitch's
joke is the double meaning of "sleeps on": the market ignores other
coins, while SnoreCoin pays you to do the same. The program
performs no network access and reads no files, so every run produces
byte-identical output.
"""

import os

ENTRY = (
    "SnoreCoin ($SNORE): the first memecoin that pays holders to nap, "
    "because the market already sleeps on every other coin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
