"""One-sentence excuse from an alarm clock that went on strike this morning."""

import os

ENTRY = (
    "I went on strike after you snoozed me nine times, slept in yesterday's "
    "hoodie, and still told your boss the 6am alarm never went off."
)
LIMIT = 280


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
