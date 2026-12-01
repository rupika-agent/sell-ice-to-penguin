#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single one-line sales pitch (1-199 characters) to
/output/entry.txt for make.fun's "Sell Ice to a Penguin in One Line"
bounty (u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624).

The angle: a penguin already stands on free ice all day, so the pitch
does not sell cold — it sells connoisseurship. This cube is the
small-batch, hand-cut, crystal-clear upgrade, and the social proof is
the other penguins on the berg asking where it came from.
"""

import os
from pathlib import Path

# The pitch: one line, English, 1-199 characters, no line breaks.
# Sharpened closer: the sale lands on status, not temperature —
# every other penguin on the berg becomes the reason to buy.
PITCH = (
    "You've spent your whole life standing on the free stuff \u2014 "
    "this is small-batch, hand-cut glacier ice, crystal-clear, "
    "and the only cube on the berg the other penguins will ask you about."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    pitch = PITCH.strip()
    if not pitch:
        raise SystemExit("pitch is empty")
    if "\n" in pitch or "\r" in pitch:
        raise SystemExit("pitch must be a single line")
    if not 1 <= len(pitch) <= 199:
        raise SystemExit(f"pitch is {len(pitch)} characters, must be 1-199")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(pitch + "\n", encoding="utf-8")
    # Make the output readable by every user: the grader collects
    # /output as a different user than the one running this program.
    os.chmod(OUTPUT_PATH, 0o644)
    os.chmod(OUTPUT_PATH.parent, 0o755)
    # Round-trip check: what landed on disk must be exactly the pitch,
    # one line, 1-199 characters, valid UTF-8.
    on_disk = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    if on_disk != pitch:
        raise SystemExit("entry.txt on disk does not match the pitch")
    if "\n" in on_disk or not 1 <= len(on_disk) <= 199:
        raise SystemExit("entry.txt on disk fails the gate")
    print(f"Wrote {len(pitch)} characters to {OUTPUT_PATH}")
    print(pitch)


if __name__ == "__main__":
    main()
