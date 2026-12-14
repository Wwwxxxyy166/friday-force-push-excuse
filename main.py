#!/usr/bin/env python3
"""Write the final Friday force-push line to /output/entry.txt.

Confidence is not a backup branch.
"""

import os

LINE = "Good news: main is now exactly as I intended. Bad news: I intended it on Friday, rewrote everyone's history, and my confidence had no backup branch."
CHAR_LIMIT = 200


def validate(line: str, limit: int) -> None:
    if len(line) > limit:
        raise ValueError(f"line is {len(line)} chars, limit is {limit}")
    if not line.strip():
        raise ValueError("line must not be empty")


def main() -> None:
    validate(LINE, CHAR_LIMIT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
