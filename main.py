"""Name a Tiny Holiday for Today: Act Two Day.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to /output/entry.txt.
"""

import os

# Revised holiday: forgive the morning, then turn the plot at noon.
# The theatre metaphor stays coherent: intermission, applause, Act Two.
ENTRY = (
    "Act Two Day: at noon, take an intermission, applaud the morning "
    "however it went, and enter the afternoon like the plot just turned."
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
