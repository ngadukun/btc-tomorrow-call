#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two sentence BTC price call for tomorrow to entry.txt.
Stdlib only. Output goes to MAKEFUN_OUTPUT_DIR when set, else the
directory that holds this script.
"""

import os
import sys

CALL = (
    "BTC LONG into tomorrow: from ~$47,800, the rebound off Saturday's "
    "$40,875 low keeps climbing toward $50,000, and a break above $48,700 "
    "opens the run as Fed-week positioning and the BlackRock-Coinbase-"
    "Fidelity quantum-resistant signature backing keep dip-buyers "
    "aggressive. "
    "The call is dead on a daily close below $45,800."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CALL + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
