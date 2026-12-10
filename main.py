#!/usr/bin/env python3
"""The Printer Excuse Open — one excuse line for a printer that dies
at the worst possible moment.

The line is a miniature story in one spoken breath: a specific place
(Room 204), a specific time (11:58 p.m.), a specific near-miss
(page 39 of a 40-page thesis), and a named witness whose quoted
kicker lands the joke. No stock paper-jam / toner / error-code lines.
Standard library only; deterministic; no network.
"""

import os

ENTRY = (
    "The library printer in Room 204 worked all week, then died at "
    "11:58 p.m. on page 39 of my 40-page thesis, and Mrs. Alvarez "
    "said, \"It can smell a deadline.\""
)

MAX_CHARS = 160  # competition gate: entry.txt must be 1-160 chars

# ENTRY is 155 chars: 97% of the gate, inside the 145-155 target band.


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
