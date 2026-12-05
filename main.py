#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt: the pick
(Bitcoin) and the reason, in the entrant's own words. The gate requires
1-140 UTF-8 characters, one line.
"""

import os

ENTRY = (
    "Bitcoin: 21M is a hard cap and gold miners can always dig more "
    "\u2014 ETF demand compounds scarcity, and no rate spike can mint "
    "one more coin."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
