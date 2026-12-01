#!/usr/bin/env python3
"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

The program writes exactly one sentence to /output/entry.txt. The line is a
fixed, hand-written excuse: no randomness, no network, no model calls, so
every run produces byte-identical output.

The excuse: a neighbour's parrot learned the Slack notification sound and
has taken over running the meeting. It is a real excuse for missing
standup, the twist lands in one breath, and the detail (the Slack ping)
is concrete enough to picture.
"""

import os
import sys

ENTRY = (
    "Sorry I missed standup: my neighbor's parrot learned my Slack "
    "notification sound and has been running the meeting without me."
)


def validate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-180 chars, one line, non-blank."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) != len(text.encode("utf-8").decode("utf-8")):
        raise ValueError("entry is not valid UTF-8 text")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-180")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
