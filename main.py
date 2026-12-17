"""The pillow texts at midnight: pick a side.

Four flips in, and both of us are exhausted.
"""
from pathlib import Path

TEXT = "You've flipped me four times tonight; pick a side, we're both exhausted."


def validate(text: str) -> str:
    """Gate checks: one line, at most 140 characters, closing period."""
    assert "\n" not in text, "entry must be a single line"
    assert text.strip() == text, "no leading or trailing whitespace"
    assert 1 <= len(text) + 1 <= 140, "outside gate 1-140"
    assert text.endswith("."), "line must end with a period"
    assert "pillow" not in text.lower(), "the pillow speaks, it does not label itself"
    return text


def main() -> None:
    validate(TEXT)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
