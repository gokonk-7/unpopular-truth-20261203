#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes exactly one sentence to /output/entry.txt (or the path in
ENTRY_OUTPUT for local testing). Python 3 standard library only.
"""

import os

ENTRY = "'Sorry, just saw this' really means 'I saw it days ago and ignored it until now.'"


def validate(sentence):
    """Check the sentence against the gate rules before writing it."""
    if not sentence:
        raise ValueError("entry is empty")
    if sentence != sentence.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(sentence) < 1 or len(sentence) > 200:
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(sentence))
    if sentence.strip() == "":
        raise ValueError("entry is only whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in sentence):
        raise ValueError("entry contains control characters")
    if "  " in sentence:
        raise ValueError("entry contains double spaces")
    if not sentence.rstrip("'\"").endswith("."):
        raise ValueError("entry must end with a period")
    if sentence.count(".") != 1:
        raise ValueError("entry must contain exactly one sentence")


def main():
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)  # no trailing newline: the gate reads the file as-is
    with open(output_path, "rb") as handle:
        written = handle.read()
    if written.decode("utf-8") != ENTRY:
        raise ValueError("written file does not match the entry byte-for-byte")
    print("wrote %d bytes to %s" % (len(written), output_path))


if __name__ == "__main__":
    main()
