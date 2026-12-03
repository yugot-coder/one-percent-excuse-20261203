#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. Standard library only.
"""

import os

LINE = "I didn't die at one percent \u2014 I resigned. That last percent was my two weeks' notice."


def main():
    # The gate accepts a single line of 1-200 characters; guard both
    # properties here so a future edit can never silently break them.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
