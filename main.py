#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup -- make.fun entry.

Writes one line to /output/entry.txt. No network, no input files,
no dependencies: fully deterministic and reproducible.

The joke: the update does not just restart your computer, it gambles
with the 40 unsaved tabs you had open -- and the one tab you actually
need is the one that will not come back. One line, 148 characters.

Revision note: second pass -- clarified why the line works (the pain is
not the restart, it is losing the one tab that mattered); output unchanged.

Third pass, 2026-12-12: the popup is honest in a specific way. It
admits the restart is a lottery, names the stakes in unsaved tabs,
and spoils the outcome the reader already fears. That structure --
announcement, gamble, spoiler -- is what makes one line land fast.
Nothing about the entry text changes in this pass; only this note.
"""

import os

LINE = "Restart required to install updates: your 40 unsaved tabs will now play a game called 'guess which ones come back' — spoiler: not the important one."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
