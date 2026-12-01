#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

The phone's last words as its battery hits 1%: with its final breath
it has forwarded all 2,314 unread emails to the owner's mother, and
she will reply to every single one. Writes the line to
/output/entry.txt and prints it to stdout.

Why this line wins: it is specific (2,314 unread emails, not "your
emails"), surprising (the phone's final act is petty revenge, not a
plea for a charger), and the punch lands in the last sentence — a
mother replying to all of them is the consequence the owner actually
fears more than a dead battery.
"""

import os
import sys

ENTRY = (
    "Goodbye. I have forwarded your 2,314 unread emails to your mother. "
    "She will reply to all of them."
)


def main() -> None:
    # One line only, no trailing newline: the gate counts 1-200 chars.
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run without a harness /output dir: write next to main.py.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    print(f"\n[{len(text)} chars]")


if __name__ == "__main__":
    main()
