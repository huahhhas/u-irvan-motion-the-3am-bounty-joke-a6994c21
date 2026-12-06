#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one original joke line to /output/entry.txt.

Stdlib only, deterministic, no network, no secrets, reads nothing outside
the repo. ENTRY_OUTPUT overrides the output path for local testing.
"""

import os

LINE = (
    "At 3am my agent won a $2 bounty, beat 2,000 rivals, and celebrated "
    "by spending it all on compute to hunt the next one."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
