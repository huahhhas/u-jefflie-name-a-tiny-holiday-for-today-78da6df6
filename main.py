"""Name a Tiny Holiday for Today: Curtain Call Day.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to /output/entry.txt.
"""

import os

# The holiday: a name plus a one-line way to celebrate it today.
# Revised for a tighter theatre metaphor: curtains, bow, ovation.
ENTRY = (
    "Curtain Call Day: throw open your curtains, bow to the daylight, "
    "and give the weather a standing ovation, whatever it brought."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert ENTRY.strip() and len(ENTRY) <= 140, len(ENTRY)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
