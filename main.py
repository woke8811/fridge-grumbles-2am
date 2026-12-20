#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM.

Writes one complaint from the refrigerator at 2 AM to
/output/entry.txt, in at most 139 characters. Voice: cold,
tired, and keeping receipts.
"""
import os

TEXT = (
    "2 AM again. You stare, I hum, nothing changes — the "
    "leftovers have seniority now and the milk is legally a cheese."
)
CAP = 139

assert "\n" not in TEXT
assert TEXT.strip() == TEXT


def main():
    # Revision: one grumble, one breath; keep it to three beats.
    assert TEXT.count(".") <= 3, "too many beats for one grumble"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    print(f"fridge-grumbles-2am: {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
