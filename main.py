#!/usr/bin/env python3
"""Write one funny line to the entry file.

The output path defaults to /output/entry.txt and can be overridden
with the OUTPUT_PATH environment variable. The line is written as
UTF-8 with no trailing newline, so every run is byte-identical.
"""

import os
from pathlib import Path

LINE = "My smartwatch told me to stand at a funeral, so I stood for the deceased, sat for my dignity."


def main() -> None:
    raw = (os.environ.get("OUTPUT_PATH") or "").strip()
    out = Path(raw) if raw else Path("/output/entry.txt")
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
