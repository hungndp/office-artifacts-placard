"""Office Artifacts: The One-Line Placard Contest.

Writes a single museum placard — one line, at most 180 characters — for an
ordinary office object treated as an ancient artifact, to /output/entry.txt.

The placard (134 chars, pure ASCII):

    Keyboard, c. 2022. Plastic and springs. Donor unknown. A flat altar on
    which a hundred small prayers were tapped daily, none answered.

Shape: object + catalogue date + material + donor, one mechanism (prayers
tapped on the keyboard-as-altar), twist word last ("answered" — the negation
lands last). One incident, no stacked escalations, deadpan curator voice.
"""

# --- The placard, split into its catalogue parts ---------------------------

OBJECT = "Keyboard"
DATE = "c. 2022"
MATERIAL = "Plastic and springs"
DONOR = "Donor unknown"
REFRAME = (
    "A flat altar on which a hundred small prayers "
    "were tapped daily, none answered."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# not only whitespace.
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"

# The full line, kept as one literal so a test can compare the assembled
# placard against it without re-deriving the parts.
EXPECTED_LINE = (
    "Keyboard, c. 2022. Plastic and springs. Donor unknown. "
    "A flat altar on which a hundred small prayers were tapped daily, "
    "none answered."
)

__all__ = ["build_placard", "check_line", "write_entry", "main"]


def build_placard() -> str:
    """Assemble the placard line from its catalogue parts."""
    head = f"{OBJECT}, {DATE}. {MATERIAL}. {DONOR}."
    return f"{head} {REFRAME}"


def check_line(line: str) -> str:
    """Enforce the competition gate: 1-180 chars, not only whitespace.

    Returns the line unchanged when it passes; raises ValueError otherwise.
    The placard is pure ASCII, so its char count equals its byte count.
    """
    if not line.strip():
        raise ValueError("placard must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"placard is {len(line)} chars, over the {MAX_CHARS}-char cap"
        )
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the placard to the output path as UTF-8, no trailing newline.

    The gate counts characters, so the file holds exactly the line — no
    trailing newline, no extra whitespace. The write is deterministic:
    the same line, byte for byte, on every run.
    """
    import os

    checked = check_line(line)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(checked)


def main() -> None:
    """Build the placard, check it against the gate, write it out."""
    line = build_placard()
    assert line == EXPECTED_LINE, "assembled placard drifted from the entry line"
    write_entry(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
