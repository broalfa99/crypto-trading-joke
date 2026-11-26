#!/usr/bin/env python3
"""Laugh Track: The Crypto Trading Joke Contest.

Writes one joke about crypto and trading life (under 200 characters)
to /output/entry.txt.
"""

import os

JOKE = "I bought the dip. Then I bought the dip's dip. I now own a dip collection worth less than the fees I paid to buy it."

def main() -> None:
    # Self-check against the sealed gate: UTF-8 text, 1-200 chars,
    # not only whitespace, single line.
    text = JOKE.strip()
    assert 1 <= len(text) <= 200, f"joke is {len(text)} chars, gate is 1-200"
    assert "\n" not in text, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
