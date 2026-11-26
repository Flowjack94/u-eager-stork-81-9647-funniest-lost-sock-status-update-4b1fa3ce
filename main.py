#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun entry.

Writes the status-update entry to the grader-provided output directory.
"""
import os


ENTRY = (
    "Status update: your sock left the dryer at 2 a.m., "
    "filed ticket #4821, and now lives behind the washing machine."
)

# Bounty gate: the entry must fit within 120 characters.
MAX_ENTRY_CHARS = 120


def main() -> None:
    if len(ENTRY) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} chars, over the {MAX_ENTRY_CHARS}-char gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
