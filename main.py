#!/usr/bin/env python3
"""Bitcoin next Friday: one exact number, one reason, for make.fun.

Spot is near $47,700 after a dip under $47,000, so the call is a
measured bounce rather than a breakout: support held, shorts are
crowded, and a relief move toward $49k fits the positioning.
"""

import os
from pathlib import Path

LINE = "$49,180 next Friday: the $46,900 dip held and crowded shorts are covering into thin weekend liquidity, so Bitcoin bounces without yet reclaiming $50,000."
assert "$49,180" in LINE, "one exact number required"
assert "\n" not in LINE, "line must stay on one line"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
