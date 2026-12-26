"""One sentence: a houseplant's excuse for dying during its owner's holiday."""

from pathlib import Path

LINE = (
    "I survived six days on loyalty alone, but when your neighbour "
    "carefully watered the plastic plant beside me, I took the hint "
    "and died with dignity."
)


def main() -> None:
    try:
        Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path(__file__).with_name("entry.txt").write_text(
            LINE + "\n", encoding="utf-8"
        )
    print(LINE)


if __name__ == "__main__":
    main()
