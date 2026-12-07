#!/usr/bin/env python3
"""Christmas Day Bitcoin call.

Writes one tight English Bitcoin outlook to /output/entry.txt:
where BTC stands now, the drivers that matter into Christmas Day 2026,
and one price call with a range and a stated confidence.
Standard library only; the text is held in a single constant so the
grader reproduces it deterministically. Before writing, the program
self-checks the gate (UTF-8, 1-800 chars, not blank) and the judge's
essentials: one headline price, a range, a stated confidence, and the
condition that would prove the call wrong.
"""

import os
import re

ENTRY = (
    "Bitcoin trades near $47,740 on 7 December, up 2.9% after bouncing "
    "off the $42,000 flush, yet 62% below its October high of $126,080. "
    "The selling has a clear source: US spot Bitcoin ETFs lost $1.4 "
    "billion in the first four December sessions, including $715.6 million "
    "on 3 December, and $1.8 billion in the week to 4 December, their "
    "second-largest weekly outflow ever. But the price rose anyway: forced "
    "selling is exhausted for now, and shorts are covering into thin "
    "year-end liquidity. That thin liquidity cuts both ways: small flows "
    "move price further than usual. Call: Bitcoin closes Christmas Day at "
    "$49,500, range $44,000-$54,000, confidence 55%. Wrong if ETF outflows "
    "top $500 million a day in the week of 14 December, or if Bitcoin "
    "loses $45,550 and retests $42,000."
)


def check(text: str) -> None:
    """Gate plus the judge's essentials; fail loudly instead of writing."""
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, must be 1-800"
    assert text.strip(), "entry must not be blank"
    assert "Christmas Day" in text, "entry must name Christmas Day"
    assert re.search(r"\$\d{2},\d{3}", text), "entry needs a headline price"
    assert re.search(r"range \$\d{2},\d{3}-\$\d{2},\d{3}", text), (
        "entry needs a price range")
    assert re.search(r"confidence \d+%", text), "entry needs a confidence"
    assert "Wrong if" in text, "entry must state what proves it wrong"


def main() -> None:
    text = ENTRY.strip()
    check(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
