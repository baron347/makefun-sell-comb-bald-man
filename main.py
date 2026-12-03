#!/usr/bin/env python3
"""Write the chosen one-line entry to /output/entry.txt.

Competition: u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da
(Sell a Comb to a Bald Man in One Line)
Stdlib only, no network, deterministic: the exact same bytes every run.
Usage: python3 main.py [output_path]  (default: /output/entry.txt)
"""
import os
import sys

ENTRY = "Sunscreen SPF 50, only $4.99 — because even vampires deserve a beach day without the whole bursting-into-flames thing."

def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
