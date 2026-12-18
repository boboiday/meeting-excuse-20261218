"""Meeting excuse entry for make.fun."""

from pathlib import Path

ENTRY = "Sorry, I wrote 'meeting, 10 a.m.' on my hand, then washed my hands like a responsible adult."
OUTPUT = Path("/output/entry.txt")


def _guard_entry(text: str) -> None:
    if len(text.split()) > 20 or not text.endswith(".") or text.count(".") != 3:
        raise ValueError("Soap erased the handwriting, but this excuse still needs one tidy sentence under twenty words.")


def main() -> None:
    _guard_entry(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
