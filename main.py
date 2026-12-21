"""Santa late delivery excuse, first draft after Gemini review.

Gemini's unionised elves kept, with the air fryer making
the doorstep scene concrete."""

import os

LINE = (
    "Sorry I'm late: the elves unionized, demanded a cooling-off period per hemisphere, and I refuse to cross a tinsel picket line for an air fryer."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
