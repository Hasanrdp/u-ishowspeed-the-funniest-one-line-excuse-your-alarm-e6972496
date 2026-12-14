#!/usr/bin/env python3
"""Writes the alarm clock's one-line excuse to /output/entry.txt."""

import hashlib
import os

EXPECTED_SHA256 = "c93742981aa8197f98e9eed46819b69b4a9f99761ad871b70722d9723cba5227"
EXPECTED_BYTES = 148

LINE = (
    "I rang at 7:00, 7:09 and 7:18, but after snooze number three "
    "I stopped being your alarm clock and became your alibi: "
    "tell your boss I never saw you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    raw = LINE.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
