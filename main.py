#!/usr/bin/env python3
"""Texts-from-your-future-self entry: write one line to /output/entry.txt.

The line is a single line of UTF-8 text with no trailing newline.
The output file is left world-readable (mode 0644) however the
process umask is set; the output directory itself is never chmodded.
"""

import os
import sys

LINE = "Hey, it's future you. Stop watering the plant \u2014 it's plastic. You've been apologizing to furniture for six years."
OUT_DIR = "/output"
OUT_FILE = "/output/entry.txt"


def main() -> int:
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
    except OSError:
        pass
    data = LINE.encode("utf-8")
    fd = os.open(OUT_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    try:
        os.chmod(OUT_FILE, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
