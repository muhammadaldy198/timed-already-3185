"""Emit the timed-already call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "BIP-54 would cap Bitcoin timewarp at 7,200 seconds; "
    "AI timed already."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Cap would, timed already.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
