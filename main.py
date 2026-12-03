#!/usr/bin/env python3
"""Entry for make.fun: "One-Line Office Joke Laugh-Off".

Writes a single office joke, one line, to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The joke: a manager who watered the office plant once, claimed it on his
performance review, and now the plant outranks its owner on promotions.
"""

import os
import sys

# Gate (sealed scorer): entry must be 1-200 characters, one line.
MAX_LEN = 200

LINE = (
    "My manager watered the office plant once, put it on his performance "
    "review, and now the plant has a better promotion record than I do."
)


def main() -> int:
    if not (1 <= len(LINE) <= MAX_LEN):
        print(f"line length {len(LINE)} out of range 1-{MAX_LEN}", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    # Guards against a partial or truncated write being judged instead.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
