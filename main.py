"""Write the board-game pitch entry to /output/entry.txt."""

import os

ENTRY = (
    "HOLEY GRAIL, for two or more players. Objects: a colander, a "
    "marble, a wooden spoon. The colander is the board, its holes the "
    "spaces; the marble starts in the bottom hole, and the spoon is the "
    "royal pointer, strictly ceremonial. On your turn, point the spoon "
    "at a hole one ring farther out, call it aloud, then tilt the "
    "colander to roll the marble uphill into it. THE ONE RULE: the "
    "marble moves by gravity alone - no fingers, no spoon contact; "
    "wherever it settles is where it stays, even back at the bottom in "
    "disgrace. First to park it in a rim hole they called wins."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
