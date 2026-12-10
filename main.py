"""Entry for The Printer Excuse Open.

Writes one excuse line for a printer that failed at the worst
possible moment.
"""

from pathlib import Path

TEXT = "It printed the first page fine, then decided the rest of the document was only a rumor."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
