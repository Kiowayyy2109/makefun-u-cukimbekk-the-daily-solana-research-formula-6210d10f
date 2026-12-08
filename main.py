#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes one formula text to /output/entry.txt: a daily, ordered Solana
market-research and alerting loop with named sources, a weighted score,
hard vetoes, routed alerts with dedup, and loud failure handling.
The gate requires UTF-8 text of 1..600 characters, so the formula is
assembled from the constants below and length-checked before writing.
"""

import os

# --- Schedule -------------------------------------------------------------
RUN_TIME_UTC = "06:00"
RERUN_TIME_UTC = "18:00"          # second pass only if a P1 alert fired
DIGEST_TIME_UTC = "22:00"

# --- Scoring rubric (weights sum to 100) ----------------------------------
WEIGHTS = {"momentum": 30, "liquidity": 25, "smart money": 25,
           "safety": 20}

# --- Hard vetoes (any one kills the asset regardless of score) ------------
VETO_TOP10_HOLDERS_PCT = 60       # top-10 wallets holding more than this
VETO_RUGCHECK_MIN = 40            # Rugcheck score below this is a veto

# --- Alerting ---------------------------------------------------------------
ALERT_SCORE = 75                  # score at/above -> Telegram
ALERT_SCORE_SMS = 90              # score at/above -> Telegram + SMS
ALERT_DELTA_1H = 15               # or score jump within one hour
DEDUP_HOURS = 6                   # max one alert per asset per window
DEDUP_MOVE = 10                   # unless the score moves by this much

# --- Failure handling -------------------------------------------------------
STALE_MINUTES = 10                # feed older than this is never scored
BACKOFF_MINUTES = (1, 5, 25)      # retry ladder after 3x HTTP 429


def build_formula() -> str:
    """Assemble the formula text from the tuned constants above."""
    weights = ", ".join(f"{name} {w}" for name, w in WEIGHTS.items())
    backoff = "/".join(str(m) for m in BACKOFF_MINUTES)
    steps = [
        f"Daily {RUN_TIME_UTC} UTC (rerun {RERUN_TIME_UTC} on P1).",
        "1 INGEST: Pyth SOL/USD, Birdeye top-200, Helius webhooks (40 smart "
        "wallets), Jupiter $10k slippage, Dune flows, LunarCrush.",
        f"2 SCORE /100: {weights} (momentum 24h/7d vs SOL; smart money = "
        "wallet net buys).",
        "3 VETO at any score: mint/freeze authority live, top-10 holders "
        f">{VETO_TOP10_HOLDERS_PCT}%, LP unlocked, Rugcheck "
        f"<{VETO_RUGCHECK_MIN}.",
        f"4 ALERT >={ALERT_SCORE} (or +{ALERT_DELTA_1H}/1h) -> Telegram; "
        f">={ALERT_SCORE_SMS} -> SMS. Dedup {DEDUP_HOURS}h/asset unless move "
        f"{DEDUP_MOVE}; rest to {DIGEST_TIME_UTC} digest.",
        f"5 FAIL LOUD: stale >{STALE_MINUTES}m or 3x 429 -> backoff "
        f"{backoff}m, mark DOWN in digest, never score stale.",
    ]
    return " ".join(steps)


def main() -> None:
    text = build_formula()
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 600, f"formula is {len(text)} chars, gate is 1..600"
    assert text.strip(), "formula must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} chars, {len(encoded)} bytes")


if __name__ == "__main__":
    main()
