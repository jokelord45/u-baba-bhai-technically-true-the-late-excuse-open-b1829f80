#!/usr/bin/env python3
"""Technically True: The Late Excuse Open.

Writes one line (<=180 chars) to /output/entry.txt: the funniest excuse
for being late that is also technically true.

Drafting notes (judge order: true first, funny second, no stock
traffic/alarm lines, every word earns its place, straight face at
the door):

  - Alarm/snooze and traffic lines are explicitly stock; dropped.
  - Tautologies ("I arrived exactly when I got here") are true but
    earn no laugh; dropped.
  - Relativity time-dilation jokes stretch the literal truth at
    walking pace; a plain true line beats a wild stretched one.
  - Light really does leave the house at light speed while the
    person follows at walking pace. That contrast is literally
    true, unexpected, and sayable with a straight face.
"""

import os

# Revision 2: tightened the winning draft. "the light ... got here"
# became "light ... arrived" (two words saved, same literal truth),
# and the semicolon makes the walking-pace punch land as one snap
# instead of a trailing clause. Candidates are kept so the choice
# stays auditable; the shortest line that keeps both halves of the
# truth (light speed vs walking pace) wins, per "every word pulls
# weight".
CANDIDATES = [
    "Sorry I'm late: the light from my house got here at light speed, "
    "but I had to follow at walking pace.",
    "Sorry I'm late — light from my house arrived at light speed; "
    "I had to follow at walking pace.",
    "Sorry I'm late — word of me travels at light speed, "
    "but I still commute at walking pace.",
]


def pick() -> str:
    # Shortest alone would pick "word of me travels...", whose claim
    # is vaguer and survives scrutiny worse. Require the concrete
    # anchor ("light from my house") first, then take the shortest:
    # literal truth outranks brevity in the judge's order.
    valid = [
        c for c in CANDIDATES
        if 1 <= len(c) <= 180 and "\n" not in c
        and "light from my house" in c and "walking pace" in c
    ]
    assert valid, "no candidate keeps the literal truth inside 180 chars"
    return min(valid, key=len)


def main() -> None:
    line = pick()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
