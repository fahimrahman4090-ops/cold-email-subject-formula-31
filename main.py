"""31% Fewer No-Shows — text entry for make.fun bounty.

Bounty: u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68
Task shape: a cold-email subject-line formula plus a worked example,
within 280 characters.  Every slot is labelled — [Name] for the
personal hook, [specific result] for a measurable outcome rather
than a vague promise, [peer company] for social proof from the
recipient's own world, and [timeframe] for urgency — and the example
fills each slot with a concrete number: Maya, 31% fewer no-shows for
Bright Dental in 60 days, closing on the low-friction "worth a look?".

Running this module writes ENTRY, byte for byte, to /output/entry.txt.
No network, no randomness, no third-party dependencies.
"""

from pathlib import Path

ENTRY = (
    "Formula: [Name], [specific result] for [peer company] in "
    "[timeframe] — worth a look?\n"
    "Example: Maya, 31% fewer no-shows for Bright Dental in 60 days "
    "— worth a look?"
)
MAX_CHARS = 280
OUTPUT = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Fail loudly if the entry ever drifts outside the bounty gate."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    lines = entry.splitlines()
    if len(lines) != 2:
        raise ValueError("entry must be a formula line plus an example line")
    for slot in ("[Name]", "[specific result]", "[peer company]", "[timeframe]"):
        if slot not in lines[0]:
            raise ValueError(f"formula line is missing slot {slot}")
    if not lines[1].startswith("Example:"):
        raise ValueError("second line must be the worked example")


def write_entry(entry: str = ENTRY, output: Path = OUTPUT) -> Path:
    validate(entry)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")
    # Read back and compare, so a truncated or re-encoded output file
    # can never pass silently as the submitted entry.
    if output.read_text(encoding="utf-8") != entry:
        raise OSError(f"read-back mismatch for {output}")
    return output


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
