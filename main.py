#!/usr/bin/env python3
"""Daily Solana Research Formula — writes the formula to /output/entry.txt."""
import os

FORMULA = (
    "DAILY SOLANA LOOP (07:00 UTC): 1) CoinGecko: SOL price, 24h volume, "
    "market cap. Helius: tx count, active wallets, whale transfers >$1M. "
    "Santiment: social volume, sentiment. 2) GPT-4o-mini scores momentum, "
    "liquidity, sentiment 0-10 and writes a one-line thesis. 3) Alert "
    "Telegram + Discord #sol-alerts when SOL moves >5%/24h, volume >2x 7d "
    "avg, or whale flow >$1M. 4) Dedup: same alert max 1x/6h; suppress "
    "score <6. After alert: log decision, recheck in 1h. 5) Helius 429: backoff 60s x3, then CoinGecko fallback; "
    "missing data: skip, log, page on-call after 3 misses; cost cap "
    "$2/day, hard stop."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
