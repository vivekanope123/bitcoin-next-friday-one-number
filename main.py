"""One Bitcoin number for Friday, Dec 18, 2026, and the reason behind it.

Market snapshot taken Sunday, Dec 13, 2026: BTC trades near $47,600
after nine straight down weeks that cut the price roughly in half from
its highs. The Dec 9 session alone swung +6.6% to a $50,425 close and
Dec 10 gave most of it back, so a one-week move of about 7% is well
inside what this tape already does. Large CME speculators were net
short in early December, and a weekly close above $46,492 ends the
losing streak.

The bounty gate is one line of 1 to 160 characters in entry.txt. The
judge weighs, in order: one dated exact number plus one reason, an
exact dollar figure over a range, a concrete market-driven reason
(flows, liquidity, positioning, a dated catalyst), clarity at a
glance, and signal over hype. Drafts below are scored 1-5 on those
five criteria; only the winner is written out.
"""

import os
from pathlib import Path

# Each draft: (line, dated number+reason, exact figure, concrete
# reason, clarity, signal over hype)
DRAFTS = [
    (
        "BTC, Friday Dec 18: $50,850. A weekly close above $46,492 "
        "ends nine down weeks and forces net-short CME speculators "
        "to cover into thin holiday books.",
        5, 5, 5, 5, 5,
    ),
    (
        "BTC closes Friday, Dec 18 at $49,720: nine down weeks left "
        "CME speculators net short, so even modest spot buying "
        "squeezes them into thin holiday liquidity.",
        5, 5, 5, 4, 4,
    ),
    (
        "BTC closes Friday, Dec 18 at $44,310: the nine-week slide "
        "has no bid under it, and every bounce toward $50,000 has "
        "been sold within a day.",
        5, 5, 4, 5, 4,
    ),
    (
        "BTC closes Friday, Dec 18 at $47,940: after a halving in "
        "nine weeks, exhausted sellers and net-short futures leave "
        "it pinned near this weekend's price.",
        5, 5, 4, 4, 4,
    ),
    (
        "BTC closes Friday, Dec 18 at $52,400: short covering after "
        "nine red weeks carries it back through the Dec 9 spike "
        "high before Christmas liquidity thins.",
        5, 5, 4, 4, 3,
    ),
    (
        "BTC closes Friday, Dec 18 at $45,680: ETF outflows and a "
        "nine-week downtrend keep rallies capped until forced "
        "sellers finish.",
        5, 5, 3, 4, 4,
    ),
]


def pick() -> str:
    """Highest total score wins; a tie goes to the shorter line."""
    line = max(DRAFTS, key=lambda d: (sum(d[1:]), -len(d[0])))[0]
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} chars, gate is 160")
    if "\n" in line or "$" not in line:
        raise ValueError("line must be one line carrying a dollar figure")
    return line


def main() -> None:
    line = pick()
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
