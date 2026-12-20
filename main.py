#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

make.fun one-liner entry: writes the entry text to
$MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output).
"""
import os
from pathlib import Path

TEXT = "Snooze five: I've quit waking you and started drafting your 8:47 'sorry, traffic!!' text to your boss."

assert len(TEXT) < 140, len(TEXT)
assert "\n" not in TEXT


def main() -> None:
    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
