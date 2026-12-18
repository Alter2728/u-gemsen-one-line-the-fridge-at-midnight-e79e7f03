"""Entry for make.fun's "One Line: The Fridge at Midnight" bounty.

Writes one original one-sentence line about opening the fridge at
midnight to entry.txt in the output directory (1-280 UTF-8
characters, one sentence). The same bytes are written on every run.

Chosen by best-of-5 with distinct strategies plus a local judge
filter and a swap-order duel between the top two: the border-crossing
comparison is the surprise twist, and it avoids the stock fridge-joke
moves (sad light, snack raid, diet vow).

Strategy notes (why this line survived the filter):
- Setup is instantly visual: midnight, fridge door, cold light.
- Twist reframes leftovers as travellers at a checkpoint, so the
  humour comes from the comparison rather than a punchline grafted on.
- Two concrete props carry it: pickles (legitimate, sealed, dated)
  versus mystery soup (no label, no alibi). That contrast is the joke.
- Length sits well inside the 280-character cap, leaving the line
  punchy instead of padded, and it is exactly one sentence.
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
    target = out_dir / "entry.txt"
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry if the run is interrupted.
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(LINE, encoding="utf-8")
    tmp.replace(target)


if __name__ == "__main__":
    main()
