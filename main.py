#!/usr/bin/env python3
"""Describe Your Cat in One Line — deterministic entry writer.

Writes exactly one line (<= 200 characters) to /output/entry.txt.
Set ENTRY_OUTPUT_DIR to redirect the output directory for local tests.
"""

import os

LINE = (
    "Bimo, my cross-eyed tabby with one white paw, yells at closed doors, "
    "ignores open ones, and sleeps with his chin inside my left shoe, "
    "saving the right one for emergencies."
)


def main() -> None:
    assert len(LINE) <= 200, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
