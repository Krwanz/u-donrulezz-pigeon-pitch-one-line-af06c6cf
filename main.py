#!/usr/bin/env python3
"""Pigeon Pitch, One Line — make.fun entry.

Writes the one-line elevator pitch a city pigeon gives investors for its
startup to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os

# Revised pitch: tighter opener, a named startup with a real pigeon pun
# (PeckPay), and a closer that lands the threat on the term sheet itself
# instead of the convertible. "Your lunch" keeps the pigeon's voice.
PITCH = (
    "Hi, I'm Coo of PeckPay - we turn dropped fries into revenue. "
    "I already own 40 statues, this park bench, and your lunch. "
    "$2M seed, or I poop on the term sheet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PITCH.strip()
    assert 1 <= len(text) <= 200, f"pitch is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "pitch must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
