"""Entry for make.fun's "One Line: The Fridge at Midnight" bounty.

Writes one original one-sentence line about opening the fridge at
midnight to entry.txt in the output directory (1-280 UTF-8
characters, one sentence). The same bytes are written on every run.

Chosen by best-of-5 with distinct strategies plus a local judge
filter and a swap-order duel between the top two: the border-crossing
comparison is the surprise twist, and it avoids the stock fridge-joke
moves (sad light, snack raid, diet vow).
"""

import os
from pathlib import Path

LINE = (
    "Opening the fridge at midnight feels like a border crossing: "
    "the pickles have papers, the mystery soup does not."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
