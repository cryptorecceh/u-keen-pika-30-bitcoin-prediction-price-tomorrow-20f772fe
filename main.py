#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast to /output/entry.txt:
a specific BTC price in USD for the close of Sunday 6 December 2026
(the day after entries close), plus two sentences of reasoning.

Forecast (built 4 Dec 2026 ~05:15 WIB, from live CoinGecko data):
  BTC ~$53,700, -9.1% in 24h; Thursday's flush ran $59,466 -> $50,923
  on $116.5B volume (about 4x the ~$25-31B daily norm), breaking the
  $59k range held 27 Nov - 2 Dec. Sources: CoinGecko simple price
  (BTC $53,843, -9.11% 24h) and 24h OHLC (low $50,923, high $59,466),
  plus the 7-day market chart (daily closes $59.3k-$60.5k, 27 Nov-2 Dec)
  and 24h volume $116.5B vs $24.9B the day before.
  The call is a continuation, not a bounce: with $55,000 unreclaimed
  and thin weekend liquidity, sellers run the stops under the $50,923
  flush low and through the $50,000 psychological level to $49,800.
  Invalidation: a close back above $55,000 proves the call wrong.

Pure Python standard library only. No network, no environment reads,
no input: the output is fully deterministic.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes Sunday 6 Dec at $49,800. Thursday's flush ran "
    "$59,466 to $50,923, -9.1% on $116.5B volume, 4x normal, breaking "
    "the $59k range held since 27 Nov. Thin weekend liquidity lets "
    "sellers run stops under $50,923 and through $50,000 to $49,800. "
    "Wrong above $55,000."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = ENTRY_TEXT.strip()
    # Gate: 1-280 UTF-8 characters, not only whitespace.
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise SystemExit(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print("wrote %s (%d chars, %d bytes)"
          % (OUTPUT_PATH, len(text), len(encoded)))


if __name__ == "__main__":
    main()
