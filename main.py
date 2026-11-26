#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse.

Deterministic program: writes one line (120 characters or fewer) in which
a robot vacuum explains why it skipped a spot, to entry.txt.
Stdlib only, no network, no randomness, no model calls — the same line
every run.
"""

import os
from pathlib import Path

# The joke: the vacuum did not fail, it unionised — it cut a side deal
# with the dust, which apparently pays better than its owner does.
# A machine making peace with failure, exactly as the brief asks.
LINE = (
    "I skipped that corner on purpose. The dust and I have an agreement, "
    "and frankly, it pays better than you do."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
