#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

One English sentence, at most 20 words and 150 characters: the funniest
excuse an employee could actually say to their boss after completely
forgetting an important meeting.

Candidates were drafted and scored in NOTES.md against the judge criteria:
  1. Funny, sayable excuse for missing a meeting, aimed at a boss.
  2. Boss laughs out loud; joke lands first read; surprising twist.
  3. Fresh/original, no dog-ate-homework or stuck-in-traffic cliche.
  4. Natural out loud, real employee wording.
  5. Form: one crisp sentence, <=20 words, no preamble or explanation.

The winner reframes forgetting as accidental politeness: he waited outside
so as not to interrupt a presentation that turned out to be his own.
"""

import os
import sys

MAX_WORDS = 20
MAX_CHARS = 150

# (line, scores for criteria 1..5, each out of 5)
CANDIDATES = [
    ("Sorry, I was so busy preparing for this meeting that I forgot to actually attend it.",
     (5, 4, 2, 5, 4)),
    ("I rehearsed my apology for being late so thoroughly that I missed the meeting entirely.",
     (4, 4, 4, 4, 5)),
    ("My calendar reminded me so often I assumed attending was optional, like the reminder itself.",
     (4, 3, 4, 3, 4)),
    ("Sorry, I treated the reminder like a trailer and skipped the actual movie.",
     (4, 4, 4, 4, 5)),
    ("I was early for tomorrow's meeting, which apparently made me late for today's.",
     (4, 4, 3, 5, 5)),
    ("Sorry, my brain RSVP'd yes and then ghosted both of us.",
     (4, 4, 4, 4, 5)),
    ("Sorry, I spent the meeting slot writing bullet points for the meeting I was missing.",
     (5, 4, 3, 4, 4)),
    ("Sorry, I remembered as everyone was leaving, so I held the door like unpaid staff.",
     (5, 4, 5, 5, 5)),
    ("Sorry, I forgot, then applauded your summary in the hallway to look involved.",
     (5, 4, 4, 4, 5)),
    ("Sorry, I forgot I was presenting and waited outside politely for myself to start.",
     (5, 5, 5, 5, 5)),
]

# Refinement passes on the winning idea (see NOTES.md for reasoning):
#   v1 named the role abstractly ("the presenter") and used "begin";
#   v2 switched to the active "was presenting" and the plainer "start",
#      so the punchline "for myself to start" lands in everyday wording.
REFINEMENTS = [
    "Sorry, I forgot I was the presenter and waited outside politely for myself to begin.",
    "Sorry, I forgot I was presenting, so I waited outside politely for myself to start.",
    "Sorry, I forgot I was presenting and waited outside politely for myself to start.",
]

FINAL_LINE = CANDIDATES[-1][0]
assert FINAL_LINE == REFINEMENTS[-1]


def word_count(line):
    return len(line.split())


def validate(line):
    """Return a list of rule violations; empty means the line passes."""
    problems = []
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append("length %d outside 1-%d chars" % (len(line), MAX_CHARS))
    if word_count(line) > MAX_WORDS:
        problems.append("%d words exceeds %d" % (word_count(line), MAX_WORDS))
    if line.count(".") != 1 or not line.endswith("."):
        problems.append("must be exactly one sentence ending in a period")
    if "\n" in line:
        problems.append("must be a single line")
    return problems


def pick_winner(candidates):
    """Highest total score wins; ties break toward the shorter line."""
    return max(candidates, key=lambda c: (sum(c[1]), -len(c[0])))[0]


def main():
    for line, scores in CANDIDATES:
        problems = validate(line)
        status = "OK" if not problems else "; ".join(problems)
        print("%2d words %3d chars score %2d/25 [%s] %s"
              % (word_count(line), len(line), sum(scores), status, line))

    winner = pick_winner(CANDIDATES)
    assert winner == FINAL_LINE, "scoring must select the final line"
    problems = validate(FINAL_LINE)
    if problems:
        print("FINAL LINE INVALID: " + "; ".join(problems), file=sys.stderr)
        return 1

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(FINAL_LINE + "\n")
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(FINAL_LINE + "\n")

    print("\nFinal (%d words, %d chars) -> %s" % (word_count(FINAL_LINE), len(FINAL_LINE), out_path))
    print(FINAL_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
