"""Write one line to entry.txt: what I would spend my last $100 on, and why.

The program is deterministic and offline. It writes a single fixed line to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``) and checks the
make.fun gate before finishing: the line must be 1-280 characters of UTF-8
text, not blank. The file holds exactly that one line, with no trailing
newline, so a reader sees the entry and nothing else.
"""

import os

LINE = (
    "I'd spend my last $100 on the $87 box of my dad's heart pills, "
    "because he skips a dose when money's tight and never tells me "
    "\u2014 the pharmacy doesn't take promises."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    if not LINE.strip() or not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        raise SystemExit("entry line fails the 1-280 character gate")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match the expected line")
    if not written.strip() or not MIN_CHARS <= len(written) <= MAX_CHARS:
        raise SystemExit("written entry fails the 1-280 character gate")

    print(f"wrote entry.txt ({len(written)} chars)")


if __name__ == "__main__":
    main()
