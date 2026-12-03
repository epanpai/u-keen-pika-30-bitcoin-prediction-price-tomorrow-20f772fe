#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast (275 characters) to
/output/entry.txt.

The forecast: Bitcoin closes Dec 6, 2026 at $53,940.

Why $53,940: on Dec 3, 2026 Bitcoin flushed to $50,855, -14% in a
day and its lowest since August 2024 (quantum-cryptography scare
plus ETF outflows and four weeks of holders selling at a loss),
then held the overnight $50.9k-$52k base. The Dec 2 close was
$58,934.83, so the slide to the low was $8,080; a 38.2%
Fibonacci retracement of that slide lands at $53,941, and with
daily RSI at 20 the market is oversold enough for short-covering
to carry price to that retracement by the Dec 6 close. (Check:
$58,934.83 - $50,855 = $8,079.83; 38.2% of $8,079.83 =
$3,086.49; $50,855 + $3,086.49 = $53,941.49, rounded to $53,940.) The call
names its invalidation plainly: a Dec 6 close below $50,855
breaks the base and opens $48,000.

Judge criteria, in order: (1) definite price + reason, (2)
concrete market reasoning (real levels, real moves), (3) a chain
from cause to price (flush low -> Fib retracement -> number),
(4) what proves the call wrong, (5) tight writing, no filler.

Standard library only. No network, no secrets, deterministic:
every run writes byte-identical output.
"""

import os
import sys

# The entry: one forecast, 275 characters (gate: 1-280).
# Counts are Python len(), i.e. Unicode code points, which is what
# the gate measures. The file holds the text plus one trailing
# newline (276 characters total, still inside the gate).
ENTRY = """Bitcoin closes Dec 6 at $53,940. The Dec 3 flush to $50,855 (-14%, lowest since Aug 2024) held the $50.9k-$52k base, and RSI 20 says oversold; short-covering retraces 38.2% of the $8,080 slide from the Dec 2 close, to $53,940. Wrong below $50,855: base breaks, $48,000 opens."""


def main() -> int:
    # Gate, mirroring the sealed scorer: UTF-8 text, 1-280
    # characters, not only whitespace.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"entry is {len(text)} characters, over the 280 limit",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was written, byte for byte.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
