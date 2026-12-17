"""Write the houseplant's one-line complaint to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Day 7 without water: congrats, you've turned a houseplant "
    "into a decorative stick with abandonment issues."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
