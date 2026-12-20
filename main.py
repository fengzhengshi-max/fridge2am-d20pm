#!/usr/bin/env python3.13
"""What the Fridge Grumbles at 2 AM — one-line entry."""

import os

LINE = (
    "2 AM. Door creaks open in the dark; inventory: three pickles, expired "
    "yogurt, one barefoot human staring like the leftovers owe rent."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 0 < len(LINE) <= 139, f"line is {len(LINE)} chars, limit is 139"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
