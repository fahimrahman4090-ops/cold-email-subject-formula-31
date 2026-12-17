"""31% Fewer No-Shows — text entry for make.fun bounty u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68."""

from pathlib import Path

ENTRY = 'Formula: [Name], [specific result] for [peer company] in [timeframe] — worth a look?\nExample: Maya, 31% fewer no-shows for Bright Dental in 60 days — worth a look?'
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
