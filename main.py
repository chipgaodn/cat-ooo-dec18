"""Write one cat out-of-office auto-reply line."""

from pathlib import Path

LINE = (
    "Auto-reply: my human is on vacation until Monday, so I've been "
    "promoted to head of household. Your email is important to us and "
    "will be ignored from the warm spot on her chair."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
