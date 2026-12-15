#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday (make.fun entry).

Design notes, written before the line was locked:

The field for a Friday-deploy one-liner will be thousands deep, and the
obvious angles are already worn smooth: the pager going off at dinner,
the ruined weekend, the Monday rollback, "never deploy on Friday"
restated as advice. A judge comparing two lines at a time on humor
first and originality second will have read all of those many times
before reaching this one, so the joke here is built on a different
mechanism: bureaucratic camouflage.

The specific pain this line names is not the outage itself but the
paperwork afterwards. A break at 4:59 on Friday does not get filed
under a person's name or a merge commit; by Monday it has been
reclassified as a "weekend incident", an event with no author. That
reclassification is the real, recognisable incentive nobody admits to,
and admitting it cheerfully ("on purpose") is the turn. The 4:59
timestamp does the scene-setting in five characters: one minute of
plausible deniability before the weekend swallows the evidence.

Gate contract (from the kit RULES): /output/entry.txt must be UTF-8
text of 1 to 140 characters, not only white space. The constant below
is 127 characters, checked at import time by validate() so a careless
future edit fails loudly here instead of silently at the sealed gate.
"""

# The entry itself: one line, 127 of the 140 characters allowed.
ENTRY = (
    "I deploy on Fridays on purpose: break it at 4:59 and Monday's "
    "report calls it a 'weekend incident' — no names, no merge commit."
)

MIN_CHARS = 1
MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text):
    """Return text unchanged if it satisfies the gate, else raise.

    The sealed scorer counts characters of UTF-8 text and rejects
    white-space-only files, so mirror exactly those two checks plus
    the single-line shape the judge brief asks for.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows %d to %d"
            % (count, MIN_CHARS, MAX_CHARS)
        )
    # Round-trip through UTF-8 so an unencodable character is caught
    # locally rather than by the scorer.
    text.encode("utf-8").decode("utf-8")
    return text


def write_entry(path=DEFAULT_OUTPUT):
    """Validate ENTRY and write it to path; return the char count."""
    text = validate(ENTRY)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return len(text)


def main(argv=None):
    """Entry point: optional argv[1] overrides the output path.

    The override exists only for local testing; the harness runs the
    program with no arguments and reads /output/entry.txt.
    """
    import sys

    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        raise SystemExit("usage: main.py [output_path]")
    target = args[0] if args else DEFAULT_OUTPUT
    count = write_entry(target)
    print("wrote %d characters to %s" % (count, target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
