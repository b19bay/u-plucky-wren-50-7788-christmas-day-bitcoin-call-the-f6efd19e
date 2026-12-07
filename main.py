#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes the forecast analysis to entry.txt in the output directory.
The analysis is grounded in live market data at build time (7 Dec 2026):
spot $48,117 (CoinGecko), the 4-5 Dec flush $53,638 -> $40,833,
US spot ETF flows Dec 1-4 (Farside), and the 9 Dec Fed decision.
"""
import os

ENTRY = "Bitcoin trades $48,117 on 7 December, 17.8% above the 5 December low of $40,833 after a $12,805 flush from $53,638. US spot ETFs lost $1.38 billion in December's first four sessions, $715.6 million of it on 3 December, yet the price reclaimed $47,000. The 6 December close of $47,201 sits $34 below the 50% retracement at $47,235, so the 78.6% level at $50,897 is my call: Bitcoin at $50,900 on Christmas Day, in a $46,000-$54,000 range at 55% confidence. The Fed decides rates on 9 December. Assuming no fresh quantum headline and $40,833 holds, a daily close below $43,000 voids the bounce, a one-day ETF outflow above $700 million breaks the thesis, and a close above $53,638 voids the range top."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
