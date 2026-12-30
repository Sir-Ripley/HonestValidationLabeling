#!/usr/bin/env python3
"""Check research/product claims carry honest validation labels.
Usage: label_check.py claims.txt
Flags superlatives and accuracy claims missing a provenance label
(team fit / independently validated / illustrative / measured)."""
import re, sys

CLAIM = re.compile(r"(?i)\b(best|fastest|most accurate|outperforms|beats|proven|guaranteed|state.of.the.art|#1)\b|\b\d+(\.\d+)?\s?%")
LABEL = re.compile(r"(?i)(team fit|independently validated|illustrative|measured on|our own|not independently|benchmark|sample of)")

def main():
    if len(sys.argv) != 2:
        print(__doc__); return 2
    lines = open(sys.argv[1], errors="replace").read().splitlines()
    flagged = 0
    for i, line in enumerate(lines, 1):
        if CLAIM.search(line) and not LABEL.search(line):
            flagged += 1
            print(f"line {i}: unlabeled claim: {line.strip()[:120]}")
    print(f"{flagged} unlabeled claim(s). Add provenance: who measured, on what sample, validated by whom.")
    return 1 if flagged else 0

if __name__ == "__main__":
    raise SystemExit(main())
