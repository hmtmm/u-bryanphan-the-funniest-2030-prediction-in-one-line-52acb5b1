#!/usr/bin/env python3
"""Funniest 2030 Prediction entry: write one line to /output/entry.txt."""

import os

# Revised after a first run: a fridge ordering milk is a stock smart-home
# joke. The family group chat is a fresher, more believable 2030 slice --
# specific headcounts, AI assistants everyone will plausibly have by then,
# and the one warm, universal question no amount of technology answers.
LINE = (
    "In 2030 our family group chat will have 12 people, 9 AI assistants, "
    "and one unanswered question: what time is dinner?"
)
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "read-back does not match the line"
    assert 1 <= len(written) <= MAX_CHARS
    assert "\n" not in written.strip()
    # A 2030 prediction with the specifics the judge brief rewards.
    assert "2030" in written and "AI assistants" in written
    assert written.endswith("what time is dinner?")
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}: {written}")


if __name__ == "__main__":
    main()
