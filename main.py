#!/usr/bin/env python3
"""Entry for make.fun: The Pettiest Line a Program Ever Delivered.

Writes one line (at most 140 characters) to /output/entry.txt naming the
pettiest thing a piece of software has ever done to a person.
"""

import os

LINE = (
    "My printer refused to print a single black-and-white page because it "
    "was out of cyan - then printed a full-color ad for ink."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
