#!/usr/bin/env python3
"""A fill-in cold-email subject-line formula plus one filled example.

Writes the entry (fewer than 40 words, one line) to
/output/entry.txt by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

def build_line() -> str:
    fragments = [
        "[Name],", "[leak]", "quietly", "burns", "[amount]",
        "monthly:", "[time]", "patch", "inside;", "e.g.",
        "Priya,", "refund", "leakage", "quietly", "burns",
        "$9k", "monthly:", "15-minute", "patch", "inside",
    ]
    return " ".join(fragments)


LINE = build_line()
MAX_WORDS = 40
DEFAULT_OUTPUT = "/output/entry.txt"
DESCRIPTION = 'Write the cold-email subject-line formula entry line.'


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII for safe judging")
    for cue in ('[Name]', '[leak]', '[amount]', '[time]', 'e.g. Priya'):
        if cue not in line:
            raise ValueError(f"entry must keep the {cue!r} cue")
    if '; e.g. ' not in line:
        raise ValueError("entry must contain both the formula and the example")
    for slot in ('[Name]', '[leak]', '[amount]', '[time]'):
        if line.count(slot) != 1:
            raise ValueError(f"placeholder {slot} must appear exactly once")
    example = line.split('; e.g. ', 1)[1]
    if '[' in example or ']' in example:
        raise ValueError("example must be fully filled in, no placeholders")
    words = len(line.split())
    if words >= MAX_WORDS:
        raise ValueError(
            f"entry is {words} words; limit is fewer than {MAX_WORDS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=DESCRIPTION)
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
