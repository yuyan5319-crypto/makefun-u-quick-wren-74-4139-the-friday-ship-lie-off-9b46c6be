#!/usr/bin/env python3
"""The Friday Ship Lie-Off — writes one Friday-shipping lie
to /output/entry.txt."""

import os

ENTRY = (
    # The lie is a deferral dressed as a plan: "I will fix it on
    # Monday" sounds responsible until the second half admits Monday
    # me is a stranger who has no idea what Friday me just shipped.
    # "Responsible adult" is the tell — nobody who was actually
    # responsible would need to say it out loud on a Friday.
    #
    # The joke's mechanism is the split self. Friday me and Monday
    # me are treated as two different people with different
    # memories, so the promise to fix it is really a handoff to a
    # colleague who does not exist yet and will never be briefed.
    # "Definitely remembers" is the overcompensation: the more
    # certain the claim, the clearer it is that nothing was written
    # down, no ticket was filed, and Monday me will open the diff
    # like a stranger reading someone else's code.
    #
    # It also lands because every developer has lived it: the
    # deploy button gets pushed on the strength of a future self
    # who is imagined to be wiser, better rested, and on the clock
    # — three things Friday evening cannot verify.
    #
    # Shape is load-bearing: exactly one sentence. The commas carry
    # the whole line — if any of them were a period, the entry would
    # become multiple sentences and fail the check. There is no other
    # terminal punctuation anywhere in the string, so the regex
    # [.!?](?:\s|$) matches exactly once, at the final full stop.
    "Ship it now, I will fix it on Monday, and Monday me is a "
    "responsible adult who definitely remembers what I changed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
