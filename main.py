#!/usr/bin/env python3
"""Daily Solana Research Formula.

Writes the formula text to /output/entry.txt (UTF-8, 1-600 chars).
Standard library only. Deterministic: same output on every run.
"""

import os

FORMULA = (
    "06:00 UTC daily. 1) PULL: Helius RPC (wallet flows, mints), Birdeye "
    "(price, 24h volume, liquidity), Jupiter (routes, slippage), CoinGecko "
    "(cap, FDV), Dune (holders, DEX flows), X+Discord (sentiment). 2) SCORE "
    "0-10: volume +50% (2), holders +200/d (2), liquidity >$100k (2), whale "
    ">$250k (2), sentiment 3x (2). 3) ACT: >=7 -> Telegram+Discord alert "
    "(entry, invalidation, max 1% size); 4-6 -> watchlist. 4) DEDUP: "
    "token+signal once/6h, max 5/day, mute repeats. 5) SURVIVE: 10 rps, "
    "backoff 2^n s, 3 retries; missing feed -> skip token, page on-call; "
    "log to SQLite; weekly backtest; fail loud."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
