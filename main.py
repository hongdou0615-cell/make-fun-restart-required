"""Entry for make.fun's "Restart Required to Update: The Honest One-Line Popup".

The bounty asks for a single line (at most 199 characters) of painful
honesty for the "Restart Required to Install Updates" popup — the one that
always appears at the worst possible moment. This program writes that line
to /output/entry.txt, creating the output directory first if it is missing.
The joke, such as it is: the update is mostly cosmetic, the timing is
always terrible, and the two buttons offer a choice between losing your
work now or being nagged about it until you do.
"""

from pathlib import Path

# 189 characters: the security fix is real, but so is the icon shuffle,
# and neither cares about the essay or the forty unsaved tabs.
LINE = (
    "Restart required to install updates: a 0.3% security fix and 99.7% "
    "moving an icon. Your essay due at midnight and 40 unsaved tabs will "
    "not survive. [Restart now] [Pretend you didn't see me]"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
