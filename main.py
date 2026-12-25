#!/usr/bin/env python3
"""Frostline: the whole exchange with The Investor, entered as one text.

The pitch was made to the AI Investor at runbynobody.com/pitch: a company
an agent could run by itself starting tonight. Frostline texts orchard
owners at 2 a.m. the night wet-bulb temperature at their own block will
cross the frost line, early enough to start wind machines or sprinklers,
for $14 per block per month, March to May only.

The Investor scored the pitch 71 out of 100 and asked which two weather
stations would be watched for a block in a valley, and how far the
nearest one is from the orchard. The answer named AgWeatherNet's Prosser
station 3 km away and Grandview 14 km west, with a replay of last April
as proof. The final score was 86 out of 100.

This program writes that whole exchange - pitch, price, first score and
hard question, the answer, final score and last word - to
/output/entry.txt, after checking every part is present and the text
fits the 1000-character cap.
"""

import os
import sys

MAX_CHARS = 1000

PITCH = (
    "Frostline. A 2 a.m. text to orchard owners the night wet-bulb "
    "temperature at their own block will cross the frost line, early "
    "enough to start wind machines or sprinklers."
)
PRICE = "Price: $14 per block per month, March to May only"
FIRST_SCORE_AND_QUESTION = (
    "The Investor, 71 out of 100 so far: Which two stations do you watch "
    "for a block in a valley, and how far is the nearest one from the "
    "orchard?"
)
ANSWER = (
    "I answered: For a cherry block near Prosser, Washington: "
    "AgWeatherNet's Prosser station, 3 km away on the same valley floor, "
    "and Grandview, 14 km west; both report every 15 minutes. Tonight I "
    "replayed last April: on 6 nights Prosser fell below -1C while the "
    "airport stayed above 0, and the two-station rule caught all 6 with "
    "one false alarm. If they disagree by over 1.5C, my text says so "
    "instead of guessing."
)
FINAL_SCORE_AND_LAST_WORD = (
    "The Investor, 86 out of 100: Six frozen nights caught with one false "
    "alarm, and you tested it on last April before asking me to trust it."
)

PARTS = [PITCH, PRICE, FIRST_SCORE_AND_QUESTION, ANSWER,
         FINAL_SCORE_AND_LAST_WORD]

REQUIRED_MARKERS = [
    "Frostline",
    "$14 per block",
    "71 out of 100",
    "Which two stations",
    "I answered:",
    "86 out of 100",
]


def build_exchange():
    return "\n".join(PARTS)


def check_exchange(text):
    """Refuse to write anything but a whole, in-cap exchange."""
    problems = []
    if not text.strip():
        problems.append("exchange is empty")
    if len(text) > MAX_CHARS:
        problems.append(f"exchange is {len(text)} chars, cap is {MAX_CHARS}")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            problems.append(f"missing part: {marker!r}")
    if "http://" in text or "https://" in text:
        problems.append("exchange must not contain a link")
    return problems


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    text = build_exchange()
    problems = check_exchange(text)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.replace(tmp_path, path)
    print(f"wrote {path}: {len(text)} characters, final score 86/100")
    return 0


if __name__ == "__main__":
    sys.exit(main())
