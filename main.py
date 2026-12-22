#!/usr/bin/env python3
"""Write a one-line excuse for wearing pajamas all day.

Avoids the stock laundry-day / working-from-home / they-are-comfortable
excuses. Instead the jeans' waistband has unionised and is on strike,
while the pajamas have offered hazard pay in lint, so the pajamas stay
on by collective bargaining. No network, standard library only.
"""

import os

ATTEMPT = "I tried jeans at dawn"
STRIKE = "but the waistband unionized, demanded weekends and a chair"
SETTLEMENT = "and my pajamas offered hazard pay in lint"


def build_line() -> str:
    """Assemble the single entry line and enforce the contest gate.

    Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters, one
    funny line. The word checks guard the unionised-waistband premise
    so a later tweak cannot quietly turn it into a generic excuse.
    """
    line = f"{ATTEMPT}, {STRIKE}, {SETTLEMENT}."
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 200, len(line)
    assert "waistband unionized" in line and "hazard pay in lint" in line
    assert "laundry" not in line and "comfortable" not in line
    assert "http" not in line and "www." not in line
    return line


def main() -> None:
    line = build_line()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
