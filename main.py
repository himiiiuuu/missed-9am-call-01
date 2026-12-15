#!/usr/bin/env python3
"""Missed the 9 AM Call entry.

Writes one excuse line to /output/entry.txt for the make.fun judge.
The excuse: yesterday's meeting link, an empty room, and manners
that kept the writer smiling at nobody for forty minutes.
"""

import os

LINE = (
    "Sorry — I joined yesterday's link at 8:59 and sat smiling in "
    "an empty room for 40 minutes, too polite to leave first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
