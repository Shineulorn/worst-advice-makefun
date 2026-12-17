"""Entry for make.fun bounty: The Worst Advice You Ever Actually Followed.

Writes the entry line to /output/entry.txt as a single UTF-8 line.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# One line, at most 140 characters.
ENTRY = (
    "I invested my rent in a friend's crypto coin, and now I own "
    "4 million pictures of a frog."
)


MAX_CHARS = 140


def validate(entry: str) -> str:
    """Return the entry unchanged if it fits the bounty gate."""
    if not 1 <= len(entry) <= MAX_CHARS or "\n" in entry:
        raise ValueError("entry must be one line within the character gate")
    return entry


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
