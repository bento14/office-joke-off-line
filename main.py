#!/usr/bin/env python3
"""Office Joke-Off — a one-sentence office joke, second version.

This program's only job is to hand the judge one original joke
about office life: a single sentence, shorter than two hundred
characters, written to entry.txt in the output directory. Before
anything is written, the line is put through the gate the
competition publishes — it must be non-empty, a single line, a
single sentence, at most 199 characters, and it must end with a
full stop. The joke itself never changes between runs: the same
line is validated and written on every single run.
"""

import os
import sys
from pathlib import Path

JOKE = "I told my manager I was drowning in emails, so he sent me a calendar invite titled 'Swimming Lessons'."

GATE_LIMIT = 199
FALLBACK_DIR = "/output"
ENTRY_NAME = "entry.txt"


def gate_check(candidate: str) -> str:
    """Put a candidate line through the competition gate and hand
    back the cleaned line, or raise ValueError naming the failure.
    The checks run in gate order: something present, one line only,
    short enough, exactly one sentence closing with a full stop."""
    cleaned = candidate.strip()
    if not cleaned:
        raise ValueError("the joke came out empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the joke must fit on a single line")
    if len(cleaned) > GATE_LIMIT:
        raise ValueError(
            f"the joke runs {len(cleaned)} characters, past the {GATE_LIMIT} limit"
        )
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("the joke must be one sentence ending in a full stop")
    return cleaned


def publish(line: str, directory: str) -> Path:
    """Write the checked line into entry.txt under directory,
    creating the directory when it is missing, and hand back the
    path that was written. Only the file is touched, never the
    directory around it."""
    target_dir = Path(directory)
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / ENTRY_NAME
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def run() -> int:
    """Validate the joke, publish it, and report what happened.
    A joke that fails the gate is reported on stderr and the run
    ends with a non-zero status instead of writing anything."""
    try:
        checked = gate_check(JOKE)
    except ValueError as problem:
        print(f"invalid joke: {problem}", file=sys.stderr)
        return 1
    where = os.environ.get("OUTPUT_DIR", FALLBACK_DIR)
    destination = publish(checked, where)
    print(f"wrote {len(checked)}-char joke to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
