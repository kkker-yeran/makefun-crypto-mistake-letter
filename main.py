#!/usr/bin/env python3
"""Output the letter a friend needs after their first crypto mistake
to a text file (default /output/entry.txt).

The entry is a single fixed text. Before writing, the program validates
the text (non-empty, single line, within the competition's 700-character
limit, and carrying the letter's opening and sign-off) and refuses to
produce a partial or corrupted file: on any failure it exits non-zero
and leaves any previously written entry untouched.
"""

import argparse
import os
import sys

ENTRY = "Hey — I know that sting. Everyone's first crypto mistake feels like proof they don't belong here. It isn't. The lesson isn't 'never trust anything'; it's 'never bet more than you can laugh about losing.' Write your exit price before you buy, not after you panic. You learned it cheap — some people pay a house for it. Keep going. You've already paid the tuition, so you might as well keep the degree. — A friend who's been there"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 700


def validate_entry(text):
    """Check the entry is a single non-empty line within the limit,
    and that it still reads as the intended letter."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-empty string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    if not text.startswith("Hey — "):
        raise ValueError("entry must open with the greeting 'Hey — '")
    if not text.endswith("— A friend who's been there"):
        raise ValueError("entry must end with the friend's sign-off")
    if "never bet more than you can laugh about losing" not in text:
        raise ValueError("entry is missing its honest lesson")
    return text


def normalize_entry(text):
    """Normalize an entry before validation: strip surrounding
    whitespace and collapse any stray runs of spaces or tabs so a
    copy-paste slip cannot smuggle invisible padding into the
    letter. The letter itself is a single line, so internal
    single spaces are left untouched."""
    if not isinstance(text, str):
        return text
    normalized = " ".join(text.split())
    return normalized


def write_entry(path, text):
    """Write the validated entry directly and make it world-readable
    so the grader can read it (mode 0644).

    No tempfile is used: a tempfile would be created 0600 and could
    leak that mode through a rename. The file is written directly and
    then explicitly chmodded to 0644, because under umask 0007 a plain
    open() would otherwise leave it 0660.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


def write_letter(text=ENTRY, path=OUTPUT_PATH):
    """Validate and write one letter; return its character count."""
    entry = validate_entry(normalize_entry(text))
    write_entry(path, entry)
    return len(entry)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the crypto-mistake letter to a text file."
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_PATH,
        help="destination file (default: %(default)s)",
    )
    args = parser.parse_args(argv)
    try:
        count = write_letter(ENTRY, args.output)
    except (ValueError, OSError) as exc:
        print("error: failed to produce entry: %s" % exc, file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (count, args.output))
    return 0


if __name__ == "__main__":
    sys.exit(main())
