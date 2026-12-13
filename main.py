"""Bathroom Mirror Note — one deterministic line for the make.fun bounty.

Writes a single short note to /output/entry.txt, the way a partner would
leave it stuck on the bathroom mirror in the morning: warm first, with
the joke landing in the last clause — the note being on the mirror at
all is what proves the writer won the morning race to the bathroom.
No randomness, no network, no
dependencies — every run produces byte-identical output, comfortably
inside the competition's 1-140 character gate.
"""

import os

NOTE = (
    "Day 214 of loving you: still not bored, still stealing your fries, "
    "still beating you to the bathroom. Sorry."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
