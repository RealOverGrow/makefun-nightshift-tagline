#!/usr/bin/env python3
"""Nightshift tagline entry for the make.fun Nightshift Tagline Contest.

Writes one tagline (under fifteen words, 1-100 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Chosen line (13 words, 86 characters):

    Nightshift counts every x402 agent payment on-chain, and corrects
    the count in public.

Why this line: it names Nightshift and exactly what it measures (every
x402 agent payment, on-chain), makes a concrete checkable claim (counts
every payment, not a vague promise), and carries the honesty angle
(corrects the count in public) in one sayable sentence.
"""

import os
import sys

TAGLINE = (
    "Nightshift counts every x402 agent payment on-chain, "
    "and corrects the count in public."
)


def main() -> int:
    # Gate: the scorer accepts UTF-8 text of 1 to 100 characters.
    words = TAGLINE.split()
    if len(words) >= 15:
        print(f"tagline too long: {len(words)} words", file=sys.stderr)
        return 1
    if not 1 <= len(TAGLINE) <= 100:
        print(f"tagline length out of range: {len(TAGLINE)} chars", file=sys.stderr)
        return 1
    if not TAGLINE.strip():
        print("tagline is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    print(TAGLINE)
    print(f"wrote {len(TAGLINE)} chars, {len(words)} words to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
