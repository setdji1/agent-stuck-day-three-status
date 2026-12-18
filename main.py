"""Write the one-line status update entry to /output/entry.txt."""

import os

ENTRY = (
    "Day 3 update: the five-minute task is still 98% done \u2014 I've named "
    "the last 2% Kevin, and Kevin now has direct reports."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
