"""Entry for the make.fun bounty AI Stocks or Bitcoin: One Line, One Year Out.

Rebuilt v2, duel-checked against the round-1 sample: the prediction
opens the line instead of hiding mid-sentence, and a single parallel
contrast does all the work — contracted renewals on one side, an
unsigned next buyer on the other. The output runs 163 characters,
comfortably inside the 180-character gate for this bounty.
"""

import os
from pathlib import Path

ENTRY = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "their customers sign renewals; Bitcoin's only customer is the "
    "next buyer, and he hasn't signed anything."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
