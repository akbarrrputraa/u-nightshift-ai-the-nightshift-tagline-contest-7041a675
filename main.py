#!/usr/bin/env python3
"""The Nightshift Tagline Contest — make.fun bounty
u-nightshift-ai-the-nightshift-tagline-contest-7041a675.

Writes a single original tagline to /output/entry.txt.
Stdlib only, fully deterministic: the same line every run.
"""

import os

LINE = "Nightshift counts the real x402 agent-payments economy, and corrects itself in public."
# 86 characters, 12 words: names Nightshift + the real x402 economy it
# measures on-chain, makes a concrete claim, and carries the honesty
# angle — numbers corrected in public, trust over hype.


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 100 characters,
    # not only white space. Fail loudly instead of shipping an invalid line.
    assert 1 <= len(LINE) <= 100, "line must be 1-100 characters"
    assert len(LINE.split()) < 15, "line must be under 15 words"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
