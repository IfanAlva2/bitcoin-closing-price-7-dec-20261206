#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — one exact price call plus one
sentence of concrete reasoning, written to /output/entry.txt (1-240 chars).

The call: $44,180 for the Binance BTC/USDT daily close on 7 December 2026.
The reason: the bounce off the $40,833 low (5 Dec, 14-day RSI 12.6, extreme
oversold) stalls below the $45,000 resistance, capped by $5.24B of ETF
outflows and pre-FOMC caution (FOMC 8-9 Dec). One price, one sentence,
no range, no second guess.
"""
import os

TEXT = (
    "$44,180. Bitcoin closes 7 December at that level as its bounce off the "
    "$40,833 low on 14-day RSI 12.6 stalls below $45,000 resistance, with "
    "$5.24B of ETF outflows and pre-FOMC caution capping the rebound."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
