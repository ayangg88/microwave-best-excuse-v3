#!/usr/bin/env python3
"""The Microwave's Best Excuse.

A one-line entry for the make.fun bounty of the same name. The program
holds the excuse as a single constant, checks it is a well-formed
one-liner, and writes it byte-for-byte to the output file.
"""

from pathlib import Path

# Why the line works: the microwave talks like a bored office worker
# handing in a resignation — the heating element "handed in its notice"
# on a weekday, as if it had a contract — and then confesses the cover-up
# in plain sight: the plate still spins, the food stays cold, and the
# appliance is just performing busyness. The joke lands because the
# machine narrates its own failure with total, unbothered confidence.

ENTRY = "My heating element handed in its notice on Tuesday, so now I just spin the plate and look busy."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = ENTRY
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be between 1 and 280 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    main()
