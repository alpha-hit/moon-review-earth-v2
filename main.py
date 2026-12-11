#!/usr/bin/env python3
"""The Moon's Review of Earth, final round — one line, in the Moon's voice.

Round 2 taught the lesson: the tides-and-flag landlord complaint climbed
from 28% to 48%, but the neighbour one place below us used the same
tides-and-flag angle, so that scene is now crowded. The final round
pivots to a sight only the Moon ever gets: every night, eight billion
people switch on their lights at once, and from a quarter of a million
miles away the whole dark side of Earth sparkles like a sky full of
stars. The twist writes itself — the creatures down there, who can
barely see the stars for their own glare, look an awful lot like they
are trying to become stars themselves. One sentence, 122 characters,
inside the 1-140 gate. Every number is real: roughly eight billion
people, every night, city lights visible from the Moon.

The script keeps the review in one constant, audits it against the
competition's rules (exactly one line, 1-140 characters, the Moon
speaking in the first person about a scene it actually watches, no
recycled angle from the earlier rounds), prints it, and stores the
same bytes in $MAKEFUN_OUTPUT_DIR/entry.txt — or in a local entry.txt
when that variable is absent — then reads the file back to prove the
stored copy is byte-for-byte identical. Python standard library only.
No clock, no network, no randomness: repeated runs produce identical
bytes.
"""

import hashlib
import os
import sys
from pathlib import Path

REVIEW = (
    "Every night I watch eight billion of you light up the dark "
    "— from up here it looks like you're all trying to be stars too."
)

EXPECTED_CHARS = 122
EXPECTED_WORDS = 26
REVIEW_SHA256 = (
    "97efd6bf247997cc57401b5cede3ff4356817f4ade686b1d209ab4ef025798fe"
)

# What makes this the Moon speaking: it watches, it counts the
# people, it names the scene it sees nightly, and it stands "up here".
MOON_BEATS = (
    "I watch",          # first person, the Moon looking down
    "eight billion",    # the count only a whole-Earth witness can make
    "light up the dark",  # the nightly scene, seen from space
    "from up here",     # the Moon's vantage point, nowhere else
    "stars",            # the twist: humans imitating the sky
)

# Angles already used (round 1's verdict, round 2's landlord complaint,
# and the two drafted-but-rejected final-round angles) are banned
# outright, so this entry cannot slide back into a crowded scene.
RECYCLED_PHRASES = (
    "garden",
    "construction site",
    "can't decide",
    "whether it's",
    "humans are strange",
    "strange creatures",
    "footprints",
    "golf ball",
    "faded flag",
    "tides",
    "dark side",
    "intermission",
    "steal your sun",
)


def audit(review):
    """Audit the finished review against the competition's rules."""
    problems = []
    if "\n" in review or "\r" in review:
        problems.append("review spans more than one line")
    if not 1 <= len(review) <= 140:
        problems.append(f"review is {len(review)} characters, not 1-140")
    if len(review) != EXPECTED_CHARS:
        problems.append(f"char count {len(review)} != {EXPECTED_CHARS}")
    if len(review.split()) != EXPECTED_WORDS:
        problems.append(f"word count {len(review.split())} != {EXPECTED_WORDS}")
    digest = hashlib.sha256(review.encode("utf-8")).hexdigest()
    if digest != REVIEW_SHA256:
        problems.append("review checksum mismatch")
    for beat in MOON_BEATS:
        if beat not in review:
            problems.append(f"review lost its Moon-voice beat: {beat}")
    lowered = review.lower()
    for phrase in RECYCLED_PHRASES:
        if phrase in lowered:
            problems.append(f"review reuses a banned angle: {phrase}")
    if "  " in review:
        problems.append("review holds a double space")
    if not review.endswith("."):
        problems.append("review lacks its closing full stop")
    if review.count(". ") != 0:
        problems.append("review holds more than one sentence")
    first_clause = review.split("—")[0]
    if "I watch" not in first_clause:
        problems.append("review does not open with the Moon watching")
    if not review.startswith("Every night"):
        problems.append("review does not open on the nightly scene")
    if " you " not in review and not review.startswith("you"):
        problems.append("review never addresses Earth directly")
    if review != review.strip():
        problems.append("review carries leading or trailing whitespace")
    return problems


def publish():
    """Audit, print, and store the Moon's review."""
    problems = audit(REVIEW)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    print(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        destination = Path(out_dir) / "entry.txt"
    else:
        destination = Path(__file__).resolve().parent / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = (REVIEW + "\n").encode("utf-8")
    destination.write_bytes(payload)
    os.chmod(destination, 0o644)  # graders expect entry.txt mode 0644
    if destination.read_bytes() != payload:
        print("FAIL: entry.txt read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(publish())
