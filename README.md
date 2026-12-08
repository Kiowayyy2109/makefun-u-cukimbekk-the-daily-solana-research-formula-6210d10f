# makefun-u-cukimbekk-the-daily-solana-research-formula-6210d10f

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Kiowayyy2109/makefun-u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Kiowayyy2109/makefun-u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A daily Solana research formula as a runnable program: `main.py` assembles a 06:00 UTC research-and-alerting loop — Pyth/Birdeye/Helius/Jupiter/Dune/LunarCrush ingest, a 0–100 weighted score (momentum 30, liquidity 25, smart-money flow 25, safety 20), hard vetoes (live mint/freeze authority, top-10 holders >60%, unlocked LP, Rugcheck <40), Telegram/SMS alerts at score ≥75/≥90 with 6-hour dedup and a 22:00 digest, and loud failure handling (staleness guard, 1/5/25-minute backoff) — and writes it to `/output/entry.txt` within the 600-character gate.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=8b9bbsfs&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
