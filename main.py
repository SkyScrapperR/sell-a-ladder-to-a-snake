#!/usr/bin/env python3
"""Entry for make.fun: "Sell a Comb to a Bald Man in One Line".

Writes one sales line selling something absurd to the person who needs
it least to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

Why this line: an umbrella to a duck is a genuinely absurd pair — the
duck is waterproof, it needs an umbrella least of all — where the old
ladder pitch sold a useful thing to someone who could actually use it,
and its closing line was sincere, not a joke.
The pitch names the thing, the price and the buyer, plays dead straight,
and the laugh lands in the last few words: a lifetime of getting wet and
calling it a personality ends today. No comb-and-bald-man retelling,
as the brief rewards.
"""

import os
import sys

LINE = (
    "Umbrella, $19 \u2014 for the duck: a lifetime of getting wet and "
    "calling it a personality ends today."
)


def main() -> int:
    if not (1 <= len(LINE) <= 199):
        print(f"line length {len(LINE)} out of range 1-199", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
