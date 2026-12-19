#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner.

Writes a single funny text message from a mom who just learned to text
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: all caps, no apostrophes, a reply meant for one kid that went
to the whole family group chat -- and it lands on the kid's childhood
secret. 118 characters, one line, no trailing newline.
"""

import os

LINE = (
    "HI SWEETIE ITS MOM I JUST LEARNED TO TEXT AND I ACCIDENTALLY "
    "TOLD THE WHOLE FAMILY YOU STILL SLEEP WITH TEDDY LOVE MOM"
)


def validate_line(line: str) -> str:
    """Check the line meets the gate: 1-120 chars, one line, not blank."""
    if not line or line.strip() == "":
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 120:
        raise ValueError(f"entry is {len(line)} chars, over the 120 limit")
    return line


def main() -> None:
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file's character count is exactly the line's.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Round-trip check: what landed on disk must be exactly the validated line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("entry.txt on disk differs from the validated line")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
