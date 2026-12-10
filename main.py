#!/usr/bin/env python3
"""Office Joke-Off — make.fun entry (v2).

Writes one original office-life joke, a single sentence under 200
characters, to /output/entry.txt.

The joke: an employee tells the manager he is drowning in emails,
and the manager responds by literally booking him swimming lessons.
The laugh comes from the literalisation — a dead metaphor taken at
face value by the one person paid to help — and from the punchline
arriving as a calendar invite, the office's own weapon, titled
'Swimming Lessons'. No "this meeting could have been an email", no
reply-all, no synergy: the setup is the inbox, the turn is the
manager's helpfulness, and the punchline is the invite itself.
"""

import os
import sys

JOKE = "I told my manager I was drowning in emails, so he sent me a calendar invite titled 'Swimming Lessons'."

MAX_CHARS = 199

OUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def validate(text: str) -> str:
    """Enforce the gate before anything is written: one sentence,
    1-199 characters, no blank or multi-line text."""
    line = text.strip()
    if not line:
        raise ValueError("joke is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"joke is {len(line)} chars, over the {MAX_CHARS} limit")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("joke must be exactly one sentence ending in a period")
    return line


def write_entry(text: str) -> str:
    """Write the validated joke to the output file, clearing only
    the file itself — never the output directory."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return OUT_FILE


def main() -> int:
    try:
        line = validate(JOKE)
    except ValueError as exc:
        print(f"invalid joke: {exc}", file=sys.stderr)
        return 1
    path = write_entry(line)
    print(f"wrote {len(line)}-char joke to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
