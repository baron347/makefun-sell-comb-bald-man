#!/usr/bin/env python3
"""Write this competition's one-line sales entry to a text file.

Competition: u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da
(Sell a Comb to a Bald Man in One Line)

The entry itself is fixed: it sells Sunscreen SPF 50 to vampires, in a
single line of at most 199 characters. This script does only three
things, in order: validate that fixed line against the competition
rules, resolve where to write it, and write exactly those bytes
followed by one newline. Stdlib only, no network, deterministic —
every run produces the same bytes.

Usage:
    python3 main.py [output_path]

The default output path is /output/entry.txt.
"""

import os
import sys

# The entry. Do not edit this string: it is the submitted line, and
# any change to it — even one character — changes the submission.
ENTRY = "Sunscreen SPF 50, only $4.99 — because even vampires deserve a beach day without the whole bursting-into-flames thing."

# Competition limit: a single line, no more than 199 characters.
MAX_ENTRY_LENGTH = 199


def validate_entry(text):
    """Check a candidate entry against the competition rules.

    Rules enforced here, before anything is written:
      * it must be text, 1 to 199 characters long;
      * it must be a single line (no line breaks of any kind);
      * it must encode cleanly as UTF-8.

    Returns the text unchanged when it passes. Raises ValueError
    with a specific message naming the broken rule otherwise, so a
    bad entry fails loudly instead of being written silently.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text, got %s" % type(text).__name__)
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_ENTRY_LENGTH)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no line breaks allowed")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not valid UTF-8 text: %s" % exc) from exc
    return text


def resolve_output_path(argv):
    """Pick the output path from the command line, or the default.

    Only the first extra argument is used as the path. A blank
    argument is rejected here, rather than later failing obscurely
    while trying to open a file with no name.
    """
    if len(argv) > 1:
        path = argv[1]
        if not path or not path.strip():
            raise ValueError("output path must not be empty")
        return path
    return "/output/entry.txt"


def write_entry(path, text):
    """Validate the entry, then write it plus one newline to path.

    The parent directory is created when needed. The file is opened
    as UTF-8 with Unix newlines so the bytes on disk are exactly the
    entry followed by "\\n", on any platform.
    """
    checked = validate_entry(text)
    if os.path.isdir(path):
        # A directory cannot hold the entry: fail with a clear message
        # instead of letting open() raise a bare "Is a directory" error
        # (or, worse, silently writing somewhere unexpected).
        raise IsADirectoryError(21, "output path is a directory, not a file", path)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(checked + "\n")


def main(argv=None):
    """Entry point: resolve the path, write the entry, report errors."""
    args = list(sys.argv if argv is None else argv)
    try:
        output_path = resolve_output_path(args)
        write_entry(output_path, ENTRY)
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
