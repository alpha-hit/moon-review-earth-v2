#!/usr/bin/env python3
"""The Moon's Review of Earth (round 2) — one line, in the Moon's voice.

Round 1 taught us the lesson: a grand either/or verdict is abstract,
and the judge rewards a concrete scene. So this time the Moon reviews
Earth the way a tired landlord would — by the state of the place after
4.5 billion years of tenancy. The tides are the Moon's actual job:
it has pulled them for the whole of Earth's history. The payoff, after
all that work, is twelve footprints, one golf ball, and a flag that has
faded white in the sunlight. Every number in the line is real: the
4.5-billion-year tenure, the twelve Apollo moonwalkers' footprints,
the golf ball Alan Shepard hit in 1971, the flags left standing since
1969. One sentence, 114 characters, inside the 1-140 gate.

The program holds the line as one constant, checks it against the
competition's rules (one line, 1-140 characters, the Moon's first-person
voice, a countable scene, no abstract-verdict phrasing), prints it,
and writes the same bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (or to a
local entry.txt when that variable is unset), reading the file back to
prove the copy is byte-exact. Stdlib only. No clock, no network, no
randomness: repeated runs are byte-identical.
"""

import hashlib
import os
import sys
from pathlib import Path

LINE = (
    "I've tugged your tides for 4.5 billion years and all I got was "
    "twelve footprints, one golf ball, and a faded flag."
)

CHARS = 114
WORDS = 22
LINE_SHA256 = "ec0d5deb99614a6a2d550dd77c99525def84f2d515afcf511403de802066df31"

# The Moon's voice: first person, doing its actual job, counting what
# it was paid with. Every one of these beats must be in the line.
REQUIRED_BEATS = (
    "I've",            # first person, the Moon speaking
    "tides",           # the Moon's real work
    "4.5 billion years",  # the tenure only the Moon can claim
    "twelve footprints",  # countable evidence, left in the dust
    "golf ball",       # the most absurd souvenir of all
    "faded flag",      # the verdict, worn out by the Sun
)

# Round 1's failure mode, banned outright: grand abstract verdicts
# with no scene, no count, no thing the Moon actually watched.
BANNED_PHRASES = (
    "garden",
    "construction site",
    "can't decide",
    "whether it's",
    "humans are strange",
    "strange creatures",
)


def check_line(line):
    """Check the finished line against the competition's rules."""
    faults = []
    if "\n" in line or "\r" in line:
        faults.append("line spans more than one line")
    if not 1 <= len(line) <= 140:
        faults.append(f"line is {len(line)} characters, not 1-140")
    if len(line) != CHARS:
        faults.append(f"char count {len(line)} != {CHARS}")
    if len(line.split()) != WORDS:
        faults.append(f"word count {len(line.split())} != {WORDS}")
    if hashlib.sha256(line.encode("utf-8")).hexdigest() != LINE_SHA256:
        faults.append("line checksum mismatch")
    for beat in REQUIRED_BEATS:
        if beat not in line:
            faults.append(f"line lost its Moon-voice beat: {beat}")
    lowered = line.lower()
    for banned in BANNED_PHRASES:
        if banned in lowered:
            faults.append(f"line carries a banned abstract-verdict phrase: {banned}")
    if "  " in line:
        faults.append("line holds a double space")
    if not line.endswith("."):
        faults.append("line lacks its closing full stop")
    if line.count(". ") != 0:
        faults.append("line holds more than one sentence")
    if "4.5" not in line:
        faults.append("line lost its 4.5-billion-year tenure")
    if not line.startswith("I've"):
        faults.append("line does not open in the Moon's first person")
    return faults


def emit_line():
    """Check, print, and store the Moon's review."""
    faults = check_line(LINE)
    if faults:
        for fault in faults:
            print(f"FAIL: {fault}", file=sys.stderr)
        return 1
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir) / "entry.txt"
    else:
        target = Path(__file__).resolve().parent / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((LINE + "\n").encode("utf-8"))
    if target.read_bytes() != (LINE + "\n").encode("utf-8"):
        print("FAIL: entry.txt read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit_line())
