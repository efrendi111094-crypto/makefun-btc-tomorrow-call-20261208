"""BTC Tomorrow: Sharpest Price Call Wins.

A deterministic, standard-library-only program that writes a one to
two sentence BTC price call for tomorrow (9 Dec 2026) to
/output/entry.txt: direction, key catalyst, exact invalidation level.

The call is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run.

Grounding (researched 8 Dec 2026, 07:20 WIB):
- BTC $47,202 (CoinGecko, 8 Dec 00:22 UTC), +1.3% in 24h, 24h range
  $46,509-$48,563; Saturday's low near $40,833 was the weakest since
  Jan 2024, and the rebound to $48,767 on 7 Dec was short-covering,
  not buying (futures open interest fell as price rose).
- U.S. spot BTC ETFs bled $1.8bn last week, the second-largest weekly
  outflow on record (BlackRock IBIT $1.54bn); Friday alone $535.7m.
  No spot bid has returned.
- The Fed decides tomorrow, 9 Dec, 14:00 ET: a 25bp hike to
  4.00-4.25% is fully priced (all 93 economists in the Reuters poll
  expect it), so the move itself cannot lift BTC -- the only surprise
  is a hawkish dot plot or 50bp talk from Chair Warsh's presser.
- Levels: immediate resistance $49,964, support $45,500 in focus.

Thesis: DOWN. A priced-in hike plus hawkish dots meets a rebound
with no buyer behind it, so BTC fades to the $45,500 support.
Invalidation is the resistance that would prove real buying
returned: any trade above $49,964 kills the call.
"""

import os

# The call, two sentences. Sentence 1 commits to one direction and
# one price path ($45,500) with the single named catalyst (tomorrow's
# Fed hike + dots, 14:00 ET) and its mechanism (priced in; the bounce
# was short-covering after $1.8bn of ETF outflows). Sentence 2 is the
# exact invalidation: a concrete price, $49,964, checkable on any
# chart. 1-400 characters per the gate; checked in main().
CALL = (
    "BTC slides to $45,500 tomorrow as the Fed's 25bp hike lands at "
    "14:00 ET -- fully priced, so a hawkish dot plot meets a rebound "
    "built on short-covering, not buying, after $1.8bn of ETF outflows "
    "last week. Call dead if BTC trades above $49,964."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = CALL
    assert 1 <= len(text) <= 400, f"call is {len(text)} chars"
    assert text.strip(), "call must not be only whitespace"
    sentences = [s for s in text.split(". ") if s.strip()]
    assert len(sentences) == 2, f"the call is {len(sentences)} sentences"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
