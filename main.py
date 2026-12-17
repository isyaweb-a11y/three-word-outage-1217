#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert (140 characters max).

The form is strict: exactly three words, then a brief parenthetical
reason.  The obvious entries blame a Friday deploy or a screaming
pager.  This one reports the incident the way a scandal sheet would:
the database has not crashed, it has eloped -- run off in the night
with every replica, which is both the technical truth (the primary
and its copies are all gone) and a small domestic tragedy.  The
parenthetical lands the second beat: no note.  Anyone who has opened
a runbook at 3 a.m. and found nothing written down will feel that.

Writes the alert to /output/entry.txt.  Standard library only.
"""

import os

ENTRY = "Database Eloped Overnight (took every replica, left no note)"


def check_form(line):
    """Exactly three words before the parenthesis, per the brief."""
    head, sep, tail = line.partition(" (")
    assert sep and tail.endswith(")"), "alert needs a parenthetical reason"
    assert len(head.split()) == 3, f"alert head is not three words: {head!r}"
    assert len(tail[:-1].split()) <= 6, "the reason stays brief"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} characters"


def main():
    line = ENTRY.strip()
    check_form(line)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
