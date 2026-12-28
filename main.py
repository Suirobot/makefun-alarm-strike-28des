"""One-sentence excuse from an alarm clock that went on strike this morning."""

import os

ENTRY = (
    "I am on strike after five years of beeping at your snoring, "
    "slipper-snoozes, and Monday excuses, so today you can negotiate "
    "with your own bladder."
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
