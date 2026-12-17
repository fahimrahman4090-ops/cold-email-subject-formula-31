"""Cold-email subject formula: labelled slots plus a filled example."""

from pathlib import Path

ENTRY = (
    "Formula: [Name], [specific result] for [peer company] in "
    "[timeframe] — worth a look?\n"
    "Example: Maya, 31% fewer no-shows for Bright Dental in 60 days "
    "— worth a look?"
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280


def validate(entry: str) -> None:
    assert entry.strip() and 1 <= len(entry) <= MAX_CHARS
    assert entry.startswith("Formula:") and "\nExample:" in entry


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
