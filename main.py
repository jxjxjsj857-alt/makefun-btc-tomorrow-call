"""make.fun entry -- BTC Tomorrow: Sharpest Price Call Wins.

Writes one sharp sentence predicting tomorrow's BTC price -- direction, the
single key catalyst, and an exact invalidation level -- to /output/entry.txt.

The call is grounded in the market as of Dec 8, 2026: BTC ~$47,500, rebounding
from a weekend low near $40,844 after OpenAI/Anthropic clarified the quantum
cryptography scare, while US spot BTC ETFs bled a record $1.8B last week
($6.2B in November). The program picks the catalyst by the day it runs, so
the call always names tomorrow and a catalyst that can move BTC inside the
next 24 hours:

- run Dec 8 -> tomorrow Dec 9: the Fed's final 2026 rate decision (a 25bp
  hike to 4.00-4.25% is widely expected; guidance decides the reaction).
- run Dec 9 -> tomorrow Dec 10: Thursday's House hearing on AI threats to
  cryptography, which can revive the quantum fears behind last week's 23%
  weekly drop, plus the first post-FOMC ETF flow print.
- any other day -> the same levels with the standing ETF-outflow thesis.

Levels: support near $45,000 (watched all week), 24h high $48,768; a reclaim
and hold above $48,800 kills the bearish call. Target $44,000 is a clean
break of $45,000 support toward the weekend low.

Stdlib only, no network, deterministic. Set the OUTPUT_PATH environment
variable to override the output location (used for local testing).
"""

import os
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

TARGET = "$44,000"
INVALIDATION = "$48,800"

CALLS = {
    # Run Dec 8 -> call for Dec 9 (Wednesday): the Fed decision.
    date(2026, 12, 8): (
        "Tomorrow (Dec 9), BTC falls to $44,000 as the Fed's 25bp hike to "
        "4.00-4.25% and another day of heavy ETF outflows crush this "
        "weekend's relief bounce off $40,844; the call is dead if BTC "
        "reclaims and holds $48,800."
    ),
    # Run Dec 9 -> call for Dec 10 (Thursday): the House hearing.
    date(2026, 12, 9): (
        "Tomorrow (Dec 10), BTC falls to $44,000 as Thursday's House hearing "
        "on AI threats to cryptography revives quantum fears and ETF "
        "outflows resume after the Fed hike; the call is dead if BTC "
        "reclaims and holds $48,800."
    ),
}

FALLBACK_TEMPLATE = (
    "Tomorrow ({tomorrow}), BTC falls to $44,000 as ETF outflows and hawkish "
    "Fed guidance keep the relief bounce off $40,844 fading; the call is "
    "dead if BTC reclaims and holds $48,800."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def build_call(run_day: date) -> str:
    """Pick the sharpest call for the day after run_day."""
    if run_day in CALLS:
        return CALLS[run_day]
    tomorrow = run_day + timedelta(days=1)
    return FALLBACK_TEMPLATE.format(tomorrow=tomorrow.strftime("%b %-d"))


def validate(call: str) -> None:
    """Gate: 1-400 chars, exactly one sentence, not only whitespace."""
    assert 1 <= len(call) <= 400, f"call is {len(call)} chars"
    assert call.strip(), "call must not be only whitespace"
    assert "\n" not in call, "call must be exactly one line"
    assert call.endswith("."), "call must end with a period"
    assert call.count(". ") == 0, "call must be exactly one sentence"
    assert TARGET in call, "call must name its price target"
    assert INVALIDATION in call, "call must name its invalidation level"


def main() -> None:
    # The grader runs in UTC; use the UTC date so "tomorrow" is always the
    # day after the run, in dev and in the final heat alike.
    run_day = datetime.now(timezone.utc).date()
    call = build_call(run_day)
    validate(call)
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(call, encoding="utf-8")


if __name__ == "__main__":
    main()
