#!/usr/bin/env python3
"""Write the alarm clock's excuse note to /output/entry.txt."""

import os

TEXT = (
    "Sorry he's late: I rang at seven sharp, he promoted the snooze button "
    "to manager, and I don't argue with management."
)


def main() -> None:
    line = " ".join(TEXT.split())
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
