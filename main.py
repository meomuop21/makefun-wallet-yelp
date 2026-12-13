"""Entry for make.fun bounty: Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line (at most 199 characters) to /output/entry.txt:
a tired wallet's Yelp-style review of the person who owns it.
"""

import os

LINE = (
    "★ One star. He buys a smart water bottle at 2 a.m., pays for a meditation app "
    "he hasn't opened since spring, and calls the round-ups 'savings.' "
    "I am not a wallet. I am a hostage with a zipper."
)


def main() -> None:
    # Self-check mirroring the sealed gate: 1-199 chars, not only whitespace.
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} chars; must be 1-199")
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
