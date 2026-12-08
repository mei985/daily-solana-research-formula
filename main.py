#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os
from pathlib import Path

ENTRY = """Solana Research Formula — 08:00 UTC, recheck 15 min.
1. Pull: Helius webhooks, Birdeye price/volume, Jupiter depth, Pyth SOL/USD, Santiment social. Cache 5 min.
2. Score: 24h vol x3, new holders x2, dev sell >10% = -5, top10 holders >40% = flag.
3. Trigger: score >=7, whale buy >$50k, or social x3 + listing rumor -> alert; else log.
4. Alert: Telegram #sol-alerts; Discord if score >=9. Dedup token+signal 6h, 30-min cooldown, max 10/day.
5. Fail-safe: 429 -> backoff 2/5/15s, 3 retries, Birdeye fallback; skip missing data, never alert on data >15 min stale; 23:00 UTC digest + cost."""

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(f"wrote {len(ENTRY)} chars to {out_dir / 'entry.txt'}")
