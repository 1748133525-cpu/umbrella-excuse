"""Write one original one-line excuse from a vanishing umbrella."""

from pathlib import Path

ENTRY = (
    "Sorry, I saw the forecast, realized I'm only loved during emergencies, "
    "and eloped with a puddle that appreciates me year-round."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert 1 <= len(entry) <= 280, "entry must be 1-280 characters"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    assert written == ENTRY, "written entry must match the validated line"
    validate(written)
    print(ENTRY)


if __name__ == "__main__":
    main()
