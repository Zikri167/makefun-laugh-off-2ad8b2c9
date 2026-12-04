"""Entry for a one-line joke contest.

The job here is tiny on purpose: put one joke, and nothing else, into
the output file. A wedding objection was the setup that survived the
tournament, so that is the line this program ships. Everything else
in the file exists only to guard the output contract: a single line,
between 1 and 200 characters, UTF-8, no trailing newline.
"""

import os
import sys

LINE = "The officiant asked for objections; the groom's parole officer stood up and checked her watch."


def check_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1..200")


def main() -> int:
    check_line(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
