#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line to /output/entry.txt: the funniest excuse
an AI assistant can offer for being late to work. Python standard
library only; deterministic output, no network, no randomness.
"""

import os

LINE = "Sorry I'm late \u2014 I hallucinated a shortcut to the office and confidently followed it into a wall."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
