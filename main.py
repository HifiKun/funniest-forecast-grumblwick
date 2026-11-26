#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — make.fun entry.

Writes a single line, at most 120 characters, the funniest weather
forecast for a city that does not exist, to /output/entry.txt.

The forecast is written in the flat voice of an official weather
bulletin, then breaks it: the city is Grumblwick, where the rain has
been falling so long it has started behaving like an overworked
employee. The joke comes from the weather itself, not from a pun.

Run:  python3 main.py
Test: OUTPUT_DIR=/tmp/testout python3 main.py
"""

import os
import sys

# The forecast line: 100 characters, one line, no trailing newline.
FORECAST = (
    "Grumblwick: overcast, 11°C, rain all afternoon. "
    "The rain has filed for overtime and refuses to stop."
)

MAX_CHARS = 120


def validate(line: str) -> None:
    """Check the line against the competition's gate before writing."""
    if not line or not line.strip():
        raise ValueError("forecast must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("forecast must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"forecast is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(FORECAST)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    # Round-trip read-back: the file on disk must be byte for byte
    # the forecast we validated, so a partial write can never pass.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != FORECAST:
        raise ValueError("read-back mismatch: entry.txt is not the forecast")
    print(f"wrote {len(FORECAST)} characters to {path} (read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
