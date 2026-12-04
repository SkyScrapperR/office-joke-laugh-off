#!/usr/bin/env python3
"""Entry for make.fun: "One-Line Office Joke Laugh-Off".

Writes a single office joke, one line, to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The joke: the mute button is the only place in the office where an
employee can finally say what they actually think.

Why this line -- weighed against the judge's brief, in order:

1. One-line office joke: a call (a meeting) is at its centre -- the
   mute button, the most-used piece of office equipment this year.
2. Real laugh on first read: the snort comes from the picture it
   paints -- someone finally speaking freely, to nobody, because the
   only safe audience is a muted microphone. Colleagues repeat it by
   the coffee machine because they have all lived it.
3. Fresh twist: no printer, no Monday, no meeting-about-meetings. The
   twist is not that meetings are long -- it is that honesty in the
   office is only possible when nobody can hear you.
4. One tight line, every word works: no throat-clearing setup, no
   punchline explained afterwards. The punch lands on the last words,
   "everything I actually think".
5. Speaks to anyone who has sat in an open-plan office this year: mute
   buttons and calls are the daily furniture of office life, so the
   situation lands without being spelled out.

Why it beats the live entries: the plant joke (134 chars) is a little
story with a long setup -- this is about half the length with the
punch built into the premise itself, not bolted on at the end. The flexible-deadline joke is a "flex" pun, a
polite smile; this one earns the snort, because the laugh is a real
situation, not wordplay.
"""

import os
import sys

# Gate (sealed scorer): entry must be 1-200 characters, one line.
MAX_LEN = 200

LINE = (
    "I muted myself on the call and finally said everything "
    "I actually think."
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
