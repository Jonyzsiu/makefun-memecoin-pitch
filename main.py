#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

The pitch: invent a memecoin that does not exist and sell it in a single
funny sentence, delivered with a completely straight face.

Why this coin: procrastination is the one trait every crypto trader
recognises in themselves but no coin has ever owned. "LaterCoin" turns the
trader's own habit into the product — the name *is* the joke, and the pitch
only works for a coin called LaterCoin. The straight-face claim ("buy now,
decide later") is a real pitch shape — a promise — and the roadmap gag
(a single sticky note that reads "eventually") is the mock use case that
sells it. Short, quotable, and fresh: no dog, no moon, no rocket.

The program writes the pitch to /output/entry.txt, exactly as the
competition harness requires, and checks it against the gate first:
the sealed scorer only accepts UTF-8 text of 1 to 160 characters that is
not only white space, so the program refuses to write a pitch that would
fail the gate instead of silently shipping an invalid entry.
"""

import os
import sys

PITCH = (
    "LaterCoin ($LATER): buy now, decide later \u2014 our roadmap is a "
    "single sticky note that reads 'eventually'."
)

OUTPUT_PATH = "/output/entry.txt"

# The gate, from the competition kit's "## The gate" section:
# /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 160


def check_gate(text: str) -> None:
    """Refuse a pitch the sealed gate scorer would mark invalid."""
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise SystemExit(
            f"pitch is {len(text)} characters, outside the gate's "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS} window"
        )
    if not text.strip():
        raise SystemExit("pitch is only white space, the gate refuses it")
    text.encode("utf-8")  # raises if the pitch is not valid UTF-8


def main() -> None:
    check_gate(PITCH)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
