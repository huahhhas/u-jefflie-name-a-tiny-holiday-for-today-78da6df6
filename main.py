"""Name a Tiny Holiday for Today.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to /output/entry.txt.
"""

import os

# The holiday: a name plus a one-line way to celebrate it today.
ENTRY = (
    "Pocket Relic Day: empty one pocket, crown its strangest find "
    "today's treasure, and tell the heroic story of how it got there."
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
