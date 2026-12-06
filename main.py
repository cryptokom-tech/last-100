"""What You'd Do With Your Last $100 entry.

Writes one line of at most 280 characters to /output/entry.txt: exactly
what the entrant would spend their last $100 on, and why.
"""

import os
import sys

ENTRY = (
    "I'd spend my last $100 on baby formula, diapers and rice, because my "
    "child can't eat my excuses \u2014 if I'm going broke, I'm going broke "
    "with food on the table."
)


def main() -> int:
    # Mirror the gate: UTF-8 text of 1-280 characters, not only white
    # space, on a single line, naming the $100 spend itself.
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 280:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    if "$100" not in ENTRY:
        return 1
    ENTRY.encode("utf-8")  # raises if not encodable
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
