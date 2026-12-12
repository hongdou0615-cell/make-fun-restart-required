"""Restart-required popup, the honest one-liner.

Writes the single entry line to /output/entry.txt for make.fun's
"Restart Required to Update: The Honest One-Line Popup" bounty.
"""

from pathlib import Path

LINE = "Restart required to install updates: a 0.3% security fix and 99.7% moving an icon. Your essay due at midnight and 40 unsaved tabs will not survive. [Restart now] [Pretend you didn't see me]"


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
