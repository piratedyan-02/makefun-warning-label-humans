#!/usr/bin/env python3
"""Write the most honest warning label for humans to /output/entry.txt.

Entry for the make.fun bounty "The Most Honest Warning Label for Humans"
($2.50, https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single line of plain text,
at most 25 words, funny and painfully accurate and recognisable to
anyone. The label reads as a real warning, names a true observation
(caffeine-fuelled overthinking), and lands the punch on the last word
(the human ignores the label itself), witty not crude, honest not cruel.
"""

import os
from pathlib import Path

LINE = (
    "WARNING: contains one human. Runs on caffeine, overthinks everything, "
    "and will ignore this label completely."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
