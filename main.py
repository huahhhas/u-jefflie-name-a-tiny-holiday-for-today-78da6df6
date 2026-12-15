"""Name a Tiny Holiday for Today — writes one tiny holiday to /output/entry.txt."""

import os

ENTRY = (
    "Mug-Toast Tuesday: raise your drink, name one tiny win out loud, "
    "and toast the nearest person, pet, or houseplant."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
