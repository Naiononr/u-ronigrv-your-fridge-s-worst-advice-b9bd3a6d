#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry.

Writes a single one-line piece of terrible advice from a smart fridge
to its owner to /output/entry.txt. Deterministic, offline, no secrets,
no network: the whole entry is this file plus the line it carries.
"""

import os

ADVICE = "Your leftovers have been in here nine days. I promoted them to a science experiment. Please do not eat the study."
# Why this line: terrible advice from a fridge to its owner, in the
# fridge's own deadpan voice, honestly trying to help. Three short
# beats: the fact, the promotion, the warning. The twist is that the
# nine-day-old leftovers are no longer food, they are research — and the
# fridge protects the research from the owner. Fresh angle: no milk, no
# crumbs, no batteries, no wifi.


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 280 characters, one line, not only white space.
    assert 1 <= len(ADVICE) <= 280, f"advice is {len(ADVICE)} chars"
    assert "\n" not in ADVICE and ADVICE.strip(), "advice must be one non-blank line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
