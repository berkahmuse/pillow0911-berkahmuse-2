"""The pillow texts at midnight: pick a side.

Four flips in, and both of us are exhausted.
"""
from pathlib import Path

TEXT = "You've flipped me four times tonight; pick a side, we're both exhausted."


def main() -> None:
    assert 1 <= len(TEXT) + 1 <= 140, "outside gate 1-140"
    assert TEXT.endswith("."), "line must end with a period"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
