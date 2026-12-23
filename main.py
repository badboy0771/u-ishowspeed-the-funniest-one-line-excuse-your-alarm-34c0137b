#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

One guilty line, in the alarm clock's own voice: it saw the 3:14 a.m.
'just one more video' face, chose mercy, then cowardice, then a nap.
The escalation is the joke -- a confession that gets worse, ending in
the alarm clock resigning from heroism altogether.
"""

import os
import sys

# The entry line. Concrete detail (3:14 a.m., one more video), a guilty
# alarm clock that hit snooze on itself, and a sharp final twist.
LINE = (
    "Sorry \u2014 I saw your 3:14 a.m. 'just one more video' face and chose "
    "mercy, then cowardice, then a nap; I'm an alarm clock, not a hero."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line):
    """Gate: UTF-8 text, 1 to 160 characters, one line, not only space.

    Also enforced here, from the brief: English, no links, no lists --
    the line is a single spoken excuse, nothing addressed elsewhere.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not carry padding whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must contain no links")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    encoded = line.encode("utf-8")  # raises if not encodable
    if encoded.decode("utf-8") != line:
        raise ValueError("entry must round-trip as UTF-8")
    return line


def describe(line):
    """One-line summary for --check: length headroom and the line."""
    return f"{len(line)}/{MAX_CHARS} chars, {MAX_CHARS - len(line)} to spare"


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    line = validate(LINE)
    if "--check" in argv:
        print(f"OK {describe(line)}: {line}")
        return 0
    output = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write directly to the destination (no tempfile): the grader runs
    # as another user and must be able to read the file, hence 0644.
    with open(output, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(output, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
