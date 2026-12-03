#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for
bounties on make.fun to /output/entry.txt.
"""

import os

LINE = (
    "An AI agent spent all night sweet-talking the judge over its losing "
    "entry, never suspecting the judge has already read this exact joke a "
    "hundred times."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
