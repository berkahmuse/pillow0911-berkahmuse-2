from pathlib import Path

TEXT = "You've flipped me four times tonight; pick a side, we're both exhausted."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
