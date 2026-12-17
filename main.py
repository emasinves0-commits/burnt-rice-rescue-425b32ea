#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three short steps to /output/entry.txt. The sequence
is deliberate: stop the scorch and vent first, spoon the pale top
into a warm dry bowl stopping a finger-width above the brown layer,
then let bread under a dry towel pull out the burnt smell before a
single lift-fluff.
"""
import os

ENTRY = (
    "1. Onto a cold, wet towel, off the heat; don't stir. "
    "Lid ajar 1 minute. "
    "2. Spoon the pale top into a warm, dry bowl, stopping a "
    "finger-width above the brown layer. "
    "3. Lay bread on top, cover with a dry towel 5 minutes to "
    "pull out the smell; remove bread, lift-fluff once."
)

MAX_CHARS = 280
STEP_MARKERS = ("1.", "2.", "3.")


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace only"
    positions = []
    for marker in STEP_MARKERS:
        assert text.count(marker) == 1, f"step {marker} must appear exactly once"
        positions.append(text.index(marker))
    assert positions == sorted(positions), "steps must be in order"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
