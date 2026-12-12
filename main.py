"""Your Dog's One-Line Yelp Review of Living With You.

Writes a single Yelp-style review, from the dog's point of view,
to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "★★★★☆ Minus one star: he leaves each morning and returns smelling "
    "of other dogs. But he apologizes to the Roomba, pays cheese tax, "
    "and pretends my stolen warm spot was never his — renewing forever."
)


def validate(line: str) -> str:
    """Enforce the gate: one line of 1 to 199 characters, not only space."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} characters, gate is 1-199")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(validate(LINE), encoding="utf-8")
    print(f"wrote {len(LINE)}-character review to {out}")


if __name__ == "__main__":
    main()
