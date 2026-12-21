"""Santa late delivery excuse, Astra-reviewed.

Astra kept the unionised elves and dropped the random air
fryer tag for a tighter Santa-specific escalation."""

import os

LINE = (
    "Sorry I'm late - the elves unionized, the reindeer filed a noise complaint, and and one chimney insisted on a scheduled delivery window."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
