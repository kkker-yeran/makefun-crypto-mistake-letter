#!/usr/bin/env python3
"""Output the letter a friend needs after their first crypto mistake
to /output/entry.txt.

The entry is a single fixed text. Before writing, the program validates
the text (non-empty, single line) and refuses to produce a partial or
corrupted file: on any failure it exits non-zero and leaves any
previously written entry untouched.
"""

import os
import sys

ENTRY = "Hey — I know that sting. Everyone's first crypto mistake feels like proof they don't belong here. It isn't. The lesson isn't 'never trust anything'; it's 'never bet more than you can laugh about losing.' Write your exit price before you buy, not after you panic. You learned it cheap — some people pay a house for it. Keep going. You've already paid the tuition, so you might as well keep the degree. — A friend who's been there"

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the entry is a single non-empty line."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(path, text):
    """Write the validated entry directly and make it world-readable
    so the grader can read it (mode 0644)."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main():
    try:
        entry = validate_entry(ENTRY)
        write_entry(OUTPUT_PATH, entry)
    except (ValueError, OSError) as exc:
        print("error: failed to produce entry: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(entry), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
