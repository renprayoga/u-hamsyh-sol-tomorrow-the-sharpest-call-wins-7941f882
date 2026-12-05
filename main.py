"""SOL Tomorrow: The Sharpest Call Wins — entry writer.

Chosen call (one short call: price, thesis, invalidation):

    SOL $67.60 tomorrow — bounce off the $62.75 flush low, up 3.8% today
    while BTC fell 2.7%, retracing 61.8% of the slide; invalid below
    $63.50.

Why this call wins (judge rubric: concrete level, real market driver,
checkable invalidation beat vague confidence):

- Concrete level: one number, not a range — $67.60. It is the 61.8%
  Fibonacci retracement of today's flush: 24h range $62.75 low to
  $70.63 high; $62.75 + 0.618 x ($70.63 - $62.75) = $67.62, called
  $67.60. The reasoning leads to the number by arithmetic, not vibes.
- Real driver: relative strength, measured today — SOL +3.8% in 24h
  while BTC -2.7%, a ~6.5-point gap, and SOL already bounced off the
  $62.75 flush low to $66.55. If BTC holds its $50k floor, SOL grinds
  up to the Fib level; no invented news, only today's tape.
- Checkable invalidation: below $63.50 — under the flush low's
  shoulder — the bounce thesis is dead and the call is wrong. A price
  anyone can verify on any chart.
- Definite and tight: one sentence, no hedging words ("maybe",
  "could", "possibly" nowhere in it).

Prices checked live at build time (CoinGecko, 4 Dec ~19:05 WIB):
SOL $66.55 (+3.8% 24h), 24h low $62.75, high $70.63; BTC $51,049
(-2.65% 24h), 24h low $50,139, high $54,814.

Rejected candidates: a $66–$70 range (the field's flood; a range is
not a call); $70+ (chasing the high after a flush — no level logic);
$63–$65 (just restating the support, no target); "SOL to the moon"
(no level, no invalidation).

Program: writes the call to /output/entry.txt, then validates its own
output — 1-300 characters, a single line, not only whitespace, and it
must contain the target price and the invalidation level — and exits
non-zero if the gate would fail. Deterministic: the call is a
constant, no input, no network, no randomness, Python 3 stdlib only.
"""

import os
import sys

ENTRY = (
    "SOL $67.60 tomorrow \u2014 bounce off the $62.75 flush low, up 3.8% "
    "today while BTC fell 2.7%, retracing 61.8% of the slide; invalid "
    "below $63.50."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 300


def _fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return -1


def _save() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def _load() -> str:
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        return handle.read()


def _check(written: str) -> int:
    entry = written.rstrip("\n")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        return _fail(f"entry is {len(entry)} characters (need 1-300)")
    if "\n" in entry or "\r" in entry:
        return _fail("entry is not a single line")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if entry != ENTRY:
        return _fail("written entry differs from the intended call")
    # The call must name its target and its invalidation, or the judge
    # has nothing checkable to score.
    if "$67.60" not in entry:
        return _fail("entry is missing the target price")
    if "invalid below $63.50" not in entry:
        return _fail("entry is missing the invalidation level")
    # The number must come with its arithmetic, or it is a guess.
    if "61.8%" not in entry:
        return _fail("entry is missing the retracement that prices the target")
    if "maybe" in entry.lower() or "could" in entry.lower():
        return _fail("entry hedges instead of calling")
    # The gate reads the whole file: exactly one trailing newline, so the
    # file holds the call and nothing else — no blank second line.
    if written != ENTRY + "\n":
        return _fail("written file is not exactly the entry plus one newline")
    return len(entry)


def run() -> int:
    _save()
    result = _check(_load())
    if result == -1:
        return 1
    print(f"OK: wrote {result}-character entry to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
