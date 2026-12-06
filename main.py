#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (at most 140 characters) to /output/entry.txt.
"""

import os

ENTRY = "In 2027, the food-bank queue in Cleveland passes the shuttered bank, and a laid-off nurse trades her wedding ring for a bag of rice."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts every character in the file,
    # so the file holds exactly the forecast line and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
