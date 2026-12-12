"""Write the honest restart popup line to the entry output file.

The program creates the output directory when needed and writes the
single entry line followed by a trailing newline.
"""

from pathlib import Path

ENTRY_LINE = (
    "Restart required to install updates: a 0.3% security fix and 99.7% "
    "moving an icon. Your essay due at midnight and 40 unsaved tabs will "
    "not survive. [Restart now] [Pretend you didn't see me]"
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
