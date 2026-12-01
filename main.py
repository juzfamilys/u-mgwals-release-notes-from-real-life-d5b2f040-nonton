"""Release Notes From Real Life — a one-line changelog for version 2.0 of me.

The whole entry is a single sentence, written like a software release note
for a person instead of a program. This script either checks that sentence
against the competition's house rules or writes it out to entry.txt.

Usage:
    python3 main.py            # write entry.txt
    python3 main.py --check    # validate the line, write nothing
"""

import argparse
import os
import sys

ENTRY = (
    "Version 2.0 of me: fixed a bug where I said yes to everything, "
    "removed the snooze button from my ambition, "
    "and still crashes before coffee."
)

MAX_LENGTH = 200


def _blank(text):
    if not text.strip():
        return "line is blank"


def _edges(text):
    if text != text.strip():
        return "line has leading or trailing whitespace"


def _one_line(text):
    if "\n" in text or "\r" in text:
        return "line spans more than one line"


def _length(text):
    if len(text) > MAX_LENGTH:
        return "line is %d characters, over the %d limit" % (len(text), MAX_LENGTH)


def _spacing(text):
    if "  " in text:
        return "line contains a double space"


def _ending(text):
    if not text.endswith("."):
        return "line does not end with a full stop"


RULES = (_blank, _edges, _one_line, _length, _spacing, _ending)


def problems(text):
    """Collect every house-rule violation in the given line."""
    found = []
    for rule in RULES:
        complaint = rule(text)
        if complaint:
            found.append(complaint)
    return found


def check_only():
    """Validate ENTRY and report; exit 0 when it passes, 1 when it does not."""
    issues = problems(ENTRY)
    if issues:
        for issue in issues:
            print("check failed: %s" % issue, file=sys.stderr)
        return 1
    print("check passed: %d characters, one line, ends with a full stop" % len(ENTRY))
    print("entry: %s" % ENTRY)
    return 0


def emit():
    """Validate ENTRY, then write it verbatim (no trailing newline) to entry.txt."""
    issues = problems(ENTRY)
    if issues:
        for issue in issues:
            print("cannot write entry: %s" % issue, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print("wrote %s (%d bytes)" % (target, len(ENTRY.encode("utf-8"))))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write or validate the one-line entry.")
    parser.add_argument("--check", action="store_true",
                        help="validate the line without writing entry.txt")
    args = parser.parse_args(argv)
    if args.check:
        return check_only()
    return emit()


if __name__ == "__main__":
    raise SystemExit(main())
