#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a tight, evidence-grounded Bitcoin outlook with one Christmas Day
2026 price call to <output>/entry.txt. Static text: no network, no clock,
no randomness, so every run is byte-identical.
"""

import os

ENTRY = (
    "Bitcoin: near $48,300 on 7 December, up ~10% in a day after crashing "
    "from $52,853 to $42,000 on 4 December, then closing $43,079 on 5 Dec "
    "and $46,429 on 6 Dec. Still down 37% in 30 days.\n"
    "\n"
    "Three drivers decide the next 18 days. ETF flows: spot ETFs lost "
    "$1.38B in December's first 4 sessions, $535.6M of it on 4 December, "
    "after November's record $6.2B outflow; the 2 Dec inflow of $190.2M "
    "broke a 10-day, $4.18B outflow streak. Leverage is flushed: $498M "
    "liquidated in 24 hours to 7 December, 60% shorts, feeding the "
    "squeeze. Thin year-end liquidity cuts both ways; the $61,243 high of "
    "the past week caps the range.\n"
    "\n"
    "Call: $52,000 on Christmas Day 2026, range $46,000-$58,000, confidence "
    "60%. Wrong if it closes a day below $44,000 or one day's ETF outflow "
    "tops $500M."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
