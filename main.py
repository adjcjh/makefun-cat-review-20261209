#!/usr/bin/env python3
"""One line: the review a cat would write about its human's life choices.

Writes a single line (at most 199 characters) to /output/entry.txt.
"""

import os

LINE = (
    "He works fourteen hours a day to afford a flat I sleep in, dates people "
    "I hide from, and brags about the can opener like it's a promotion. Two "
    "stars; would knock his laptop off the table again."
)


def main():
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
