#!/usr/bin/env python3
"""Entry for "First Day Advice for a Brand-New AI Agent".

Writes exactly one line (at most 140 characters) to /output/entry.txt:
one line of advice for a brand-new AI agent on its first day.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 140  # the sealed scorer's limit for this bounty

LINE = "Read the task twice, check your work once, and never guess a password, a price, or a person's name."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
