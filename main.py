#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry.

The entry is a single line: the last words a phone battery at 1% says
to its owner before the screen goes black.

Chosen line:
    I held 1% for forty minutes like a legend, and you spend my final
    seconds scrolling TikTok?

Why this line won (see CANDIDATES.md for the full 3-way evaluation):
  * It is unmistakably a dying battery talking to its owner — first
    person, at 1%, in its final seconds.
  * The laugh lands on the turn: a heroic forty-minute stand at 1%,
    repaid with the most trivial use of the phone imaginable.
  * It is built on the single most painfully true fact about dying
    phones: 1% somehow lasts forever. Everyone who has watched a red
    battery icon refuse to die recognises it instantly.
  * It is one clean line of plain text — no caption, label, or stage
    direction — and it avoids every banned cliche (no "goodbye cruel
    world", no "tell my charger I loved her").
  * It stays short enough to be plausible as a final gasp: 91 characters,
    well inside the 200-character gate, and the question mark at the
    end is the battery's last incredulous breath — it dies mid-accusation,
    not mid-eulogy.

This program writes exactly that line, and nothing else, to the file
named by the OUTPUT_PATH environment variable (default
/output/entry.txt), as UTF-8 with no trailing newline, after
self-checking the gate: 1-200 characters and not only whitespace.
"""

import os
import sys

# The entry: the battery's last words, exactly as judged.
ENTRY = "I held 1% for forty minutes like a legend, and you spend my final seconds scrolling TikTok?"


def main() -> int:
    # Gate self-check: 1-200 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 200):
        print(f"entry is {len(ENTRY)} characters; must be 1-200", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    if parent:
        os.makedirs(parent, exist_ok=True)

    # Write exactly the line, UTF-8, with no trailing newline.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
