"""One line from the mosquito that found you at 3 a.m."""

from pathlib import Path

LINE = (
    "3:07 a.m. in the laundry-chair waiting room, "
    "I bit your left heel; copay: one missed slap."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} characters"
    assert "\n" not in LINE
    for required in ("3:07 a.m.", "laundry-chair", "left heel"):
        assert required in LINE, f"missing {required!r}"
    out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
