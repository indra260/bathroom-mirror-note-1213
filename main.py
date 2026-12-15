"""Bathroom Mirror Note — one deterministic line for the make.fun bounty.

Writes a single short note to /output/entry.txt: the note explains its
own existence on the mirror. A romantic lipstick attempt, like in the
movies, came out looking like a ransom note, so the sticky-note version
delivers the same message instead, with the warmth landing in the final
clause. No randomness, no network, no dependencies — every run produces
byte-identical output, comfortably inside the competition's 1-140
character gate.
"""

import os

NOTE = (
    "Tried lipstick on the mirror like the movies. "
    "Looked like a ransom note. "
    "Sticky version: you're loved."
)


LIMIT = 140  # gate: UTF-8 text of 1 to 140 characters


def validate(text: str) -> None:
    """Refuse to stick up a note that left the gate or lost a beat."""
    if not text.strip() or text != text.strip():
        raise ValueError("note is blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("note must be one line")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"{len(text)} chars, gate allows 1-{LIMIT}")
    text.encode("utf-8")
    for beat in ("lipstick on the mirror", "ransom note"):
        if beat not in text:
            raise ValueError(f"note lost its beat: {beat}")
    if not text.endswith("Sticky version: you're loved."):
        raise ValueError("the warmth must land in the final clause")


def main() -> None:
    validate(NOTE)
    # ENTRY_OUTPUT lets a local test run without touching /output;
    # the grader's default path is unchanged.
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(target)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
