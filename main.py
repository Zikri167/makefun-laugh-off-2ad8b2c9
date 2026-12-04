"""The One-Line Laugh-Off entry.

Emits one short joke as UTF-8 text. The line is a fixed constant, so
every run produces exactly the same bytes.
"""

import os

ONE_LINER = "Grandpa's hearing aid only whistles when he lies about dessert."


def checked_line():
    line = ONE_LINER.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    return line


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked_line())


if __name__ == "__main__":
    main()
