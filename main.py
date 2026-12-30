# Candidate 1: "My door sensor is still sulking over the stroller that
# clipped me at Elm, so I am keeping my doors shut and my pride intact."
# Self-review: present-tense sulking and a concrete stroller, but the stake
# is only my pride, there is no third-party witness, and "intact" is a flat
# final word.
#
# Candidate 2: "My wipers just cleared you a perfect little window to watch
# me pass, and braking now would wake the man asleep against my rear door."
# Self-review: a real mechanism clash (wipers vs. braking) and a sleeping
# passenger as witness, but it drifts rider-side and ends on the weak
# picture of a door.
#
# Candidate 3 (chosen): "At 6:17 my announcement voice is calmly calling
# this Maple, and I am not braking now and making her sound wrong in front
# of everyone."
# Self-review: specific time as evidence, present-tense action ("is
# calling", "am not braking"), the stake is an irreversible relationship --
# publicly contradicting my own announcement voice -- with the whole bus as
# third-party witnesses; one joke, no "because", ends on the scene. The
# ending can still land harder: name the witnesses and put the sharpest
# word last.

import os

LINE = (
    "At 6:17 my announcement voice is calmly calling this Maple, "
    "and with forty passengers listening I am not braking now to make her a liar."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
