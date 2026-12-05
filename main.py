#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon to /output/entry.txt.
The review is one sentence (one terminal period), 1-240 characters, and packs
a verdict, a complaint, a recommendation, the room, and the bill into one
breath. It turns on a single comic idea: a restaurant with literally no
atmosphere, so dinner arrives through a helmet straw.
"""

import os

VERDICT = "One star, reluctantly"
ROOM = "the crater-side table is superb"
COMPLAINT = (
    "a restaurant with literally no atmosphere "
    "serves twelve courses through a helmet straw"
)
BILL = "the $48,000 bill \u2014 oxygen surcharge extra \u2014 makes it a once-in-a-lifetime booking"

REVIEW = f"{VERDICT}: {ROOM}, but {COMPLAINT}, and {BILL}."


def main() -> None:
    text = REVIEW.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("review must be a single line")
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"review is {len(text)} characters, must be 1-240")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("review must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print(
        f"wrote /output/entry.txt "
        f"({len(text)} characters, {len(text.encode('utf-8'))} bytes)"
    )


if __name__ == "__main__":
    main()
