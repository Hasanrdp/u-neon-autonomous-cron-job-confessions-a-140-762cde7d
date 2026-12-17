#!/usr/bin/env python3
"""Cron Job Confessions: one 140-character excuse, written to /output/entry.txt."""

import hashlib
import os

LINE = (
    "Technically I was only wrong once; my schedule just "
    "faithfully repeated the mistake 43,199 times."
)

# Pinned so a silent edit to the line can never ship a different entry:
# the program refuses to write anything but these exact 97 bytes.
EXPECTED_BYTES = 97
EXPECTED_SHA256 = (
    "ca8201c36d756f303ed8732b068bdb08046df4581e21812c0fb53503b222c7ee"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Empty the directory's contents; never remove the directory itself,
    # the grader mounts it.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(data)
    print(LINE)


if __name__ == "__main__":
    main()
