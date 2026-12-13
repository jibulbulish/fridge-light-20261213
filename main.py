#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Your Fridge Light Saw Everything at 3 A.M.

One line, spoken by the fridge light: a concrete leftover, the excuse
mumbled mid-bite, who gets blamed at breakfast, and a turn in the
final clause.

Drafting notes: I avoided the crowded lanes the brief itself primes
(cold lasagna, half a birthday cake, cold pizza, blaming the cat or
dog, sleepwalking, "just one bite"). The strongest spine was an owned
leftover (Dad's rib, so eating it is a crime with a victim), an excuse
that understates the crime out loud ("just the crispy bit", said over
a whole rib), and an impossible blame target (a baby) instead of the
usual pet.

Revision (v1 -> final): v1 ended "...you'll blame the baby, who has
no teeth yet" -- funny, but the last clause only explained the blame
and left the light a neutral narrator. The final compresses that to
"the toothless baby" and spends the saved characters on the light
itself turning accomplice ("I'll flicker like I saw nothing"), which
inverts the title's "saw everything". "Saved honey-glazed" became
"last cold": "last" raises the stakes, "cold" marks it as a leftover.

Deterministic, standard-library only. Writes /output/entry.txt when
that directory is available, otherwise ./entry.txt. The line is
validated against the competition gate (UTF-8 text, 1-160 characters,
not only white space, one line) before anything is written.
"""
import os

LINE = (
    "3 a.m.: I lit Dad's last cold pork rib while you mumbled 'just the "
    "crispy bit.' You'll blame the toothless baby at breakfast; I'll "
    "flicker like I saw nothing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip(), "entry must not be only white space"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    LINE.encode("utf-8")  # gate: UTF-8 text
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
