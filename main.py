"""Bathroom Mirror Note — one deterministic line for the make.fun bounty.

The note is an act of service small enough to be real: somebody moved
their partner's toothbrush into the good cup, the one without the chip,
and after eleven years that counts, deadpan, as a vow renewal. The
warmth is proved by the gesture before the final clause names it, and
the twist lands in the last three words with nothing after them.

Writes the line to /output/entry.txt (the harness path) and prints it.
No randomness, no network, no dependencies: every run is byte-identical
and comfortably inside the competition's 1-140 character gate.
"""

import os

NOTE = (
    "I put your toothbrush in the good cup, the unchipped one. "
    "After 11 years, that's basically a vow renewal."
)

LIMIT = 140  # gate: UTF-8 text of 1 to 140 characters, one line


def validate(text: str) -> None:
    """Refuse to stick up a note that left the gate or lost a beat."""
    if not text.strip() or text != text.strip():
        raise ValueError("note is blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("note must be one line")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"{len(text)} chars, gate allows 1-{LIMIT}")
    text.encode("utf-8")
    for beat in ("toothbrush in the good cup", "unchipped", "11 years"):
        if beat not in text:
            raise ValueError(f"note lost its beat: {beat}")
    if not text.endswith("basically a vow renewal."):
        raise ValueError("the twist must land in the final clause")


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
    print(NOTE)


if __name__ == "__main__":
    main()
