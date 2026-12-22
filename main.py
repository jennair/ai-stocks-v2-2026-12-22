"""Entry for the make.fun bounty AI Stocks or Bitcoin: One Line, One Year Out.

Mechanism: the call lands in clause one, then one parallel contrast
carries it — signed customer renewals versus a next buyer who has
signed nothing. No invented percentage targets, no second mechanism.
Output is 163 characters, inside the 180-character gate.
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
