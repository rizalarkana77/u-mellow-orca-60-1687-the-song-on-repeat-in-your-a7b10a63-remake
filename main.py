# SPDX-License-Identifier: MIT
"""Write the one-line entry for the make.fun competition
"The Song on Repeat in Your Headphones the Longest".

Format: one line, 1-200 characters, written to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Deterministic, standard library only.
"""

import os

# Beats: SONG ('September', Earth, Wind & Fire) / RITUAL
# (five years of Monday dishes) / MOMENT (a soapy spoon
# pointed at the sink on every 'ba-dee-ya') / VERDICT
# (restart the horns before the kitchen remembers it is
# Monday). The field loops night buses, dead earbuds and
# grief; this loop is joy used as a delaying tactic, and
# anyone who has heard the song can already hear it.
LINE = (
    "'September' by Earth, Wind & Fire, five years of "
    "Monday dishes: I point a soapy spoon at the sink on "
    "every 'ba-dee-ya' and restart the horns before the "
    "kitchen remembers it is Monday."
)

ANCHORS = (
    "'September' by Earth, Wind & Fire",  # song + artist
    "five years of Monday dishes",        # how long, ritual
    "point a soapy spoon at the sink",    # the gesture
    "every 'ba-dee-ya'",                  # the audible moment
    "restart the horns",                  # the replay reflex
    "before the kitchen remembers it is Monday.",
)


def validate(line: str) -> None:
    assert 1 <= len(line) <= 199, len(line)  # +newline <= 200
    assert "\n" not in line and line == line.strip()
    assert line.isascii()
    assert line.endswith("remembers it is Monday.")
    for anchor in ANCHORS:
        assert anchor in line, anchor


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
