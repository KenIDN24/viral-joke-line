#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to /output/entry.txt.
The joke is a single line of at most 280 characters.
Standard library only; no network, no input files.
"""

import os

JOKE = (
    "My toddler licked the dog's nose, "
    "then handed me a single Cheerio "
    "with the gravity of a notary, "
    "and I signed the paperwork."
)


def main():
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, "joke must be 1-280 characters"
    assert "\n" not in text, "joke must be a single line"
    assert text.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    with open("/output/entry.txt", "rb") as handle:
        written = handle.read()
    assert written.decode("utf-8") == text, "round-trip mismatch"
    assert len(written) == len(text.encode("utf-8")), "byte count mismatch"
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
