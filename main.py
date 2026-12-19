#!/usr/bin/env python3
"""Generate a fill-in cold-email subject-line formula with an example."""

import argparse
import os
from pathlib import Path

FRAGMENTS = [
    "Formula:",
    "[Name],",
    "[pain]",
    "is",
    "eating",
    "[amount]",
    "monthly;",
    "want",
    "[quick",
    "win]?",
    "Example:",
    "Marco,",
    "abandoned",
    "carts",
    "are",
    "eating",
    "$6,000",
    "monthly;",
    "want",
    "a",
    "15-minute",
    "teardown?",
]


def build_line() -> str:
    return " ".join(FRAGMENTS)


def validate(line: str) -> None:
    if not line or line != line.strip() or "  " in line:
        raise ValueError("line must have no stray whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.isascii():
        raise ValueError("line must be plain ASCII")
    if len(line.split()) >= 40:
        raise ValueError("line must be fewer than 40 words")
    if "Formula:" not in line or "Example:" not in line:
        raise ValueError("line must contain a formula and an example")
    if line.count("[") < 3 or line.count("]") < 3:
        raise ValueError("formula must contain at least three placeholders")
    if line.index("Formula:") > line.index("Example:"):
        raise ValueError("formula must come before the example")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    line = build_line()
    validate(line)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="ascii")
    os.chmod(output_path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
