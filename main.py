#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a one-to-two-sentence BTC call for tomorrow to /output/entry.txt.
The call is baked in as a constant (the grading sandbox has no network);
only tomorrow's date is computed from the system clock at runtime.
"""

import os
from datetime import date, timedelta

# --- The call (researched 7 Dec 2026) ---
# BTC ~$47,300 on 7 Dec after bouncing ~10% off the $40,810 low of 5 Dec,
# following a ~23% weekly slide, its worst week since June 2022
# (CoinDesk). The bounce still sits below every daily EMA.
# The FOMC meets 8-9 Dec and announces its decision Wed 9 Dec, 14:00 ET;
# markets heavily price a 25bp hike (CME FedWatch; ~81% hike odds).
# A hike landing on an oversold, below-EMA bounce is the sharpest
# near-term catalyst: tighter liquidity, risk-off, bounce unwinds.
DIRECTION = "falls"
TARGET = "$44,000"
INVALIDATION = "$49,000"
CATALYST = "the Fed's expected 25bp hike at 14:00 ET"


def build_call() -> str:
    """One direction, one target, one catalyst, one exact invalidation."""
    tomorrow = date.today() + timedelta(days=1)
    day = tomorrow.strftime("%-d %b")  # e.g. "9 Dec"
    return (
        f"Tomorrow ({day}): BTC {DIRECTION} to {TARGET} as {CATALYST} "
        "tightens liquidity and unwinds this week's oversold bounce. "
        f"The call is dead if BTC closes above {INVALIDATION}."
    )


def main() -> None:
    text = build_call()
    assert 1 <= len(text) <= 400, f"call is {len(text)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
