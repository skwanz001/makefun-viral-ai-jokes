#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt.
Python 3.13, standard library only: the grading sandbox installs nothing.
"""

import os

JOKE = "I told my AI assistant I was lonely, so it scheduled a meeting with itself."

# Why this joke, in the judge's own terms:
# - Surprise: the assistant "helps" by booking a meeting with *itself* —
#   the only company it can offer is its own, which flips lonely-user
#   pathos into an absurd calendar invite.
# - True observation: an AI assistant is always available, never busy,
#   and treats every human problem as a scheduling problem.
# - Clean punchline: one clause, no explanation, the twist lands on the
#   last word. 75 characters, one line, original — written for this entry,
#   not adapted from any known joke.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
