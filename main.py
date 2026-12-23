"""Emit the take-or-pay call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Pennsylvania data centers must pay 80% of peak power for 15 years; "
    "Bitcoin can unplug."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Data centers pay, Bitcoin unplugs.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
