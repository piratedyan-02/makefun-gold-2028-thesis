#!/usr/bin/env python3
"""Entry for the make.fun bounty 'Gold by 2028: One Sharp Thesis Line' (https://make.fun/bounty/u-anhtan7d123-gold-by-2028-one-sharp-thesis-line-1acb15b7).

Writes one fixed text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Deterministic, no network.
"""
import os
from pathlib import Path

LINE = 'By 2028 gold will be higher: central banks are buying insurance against their own currencies, and insurance gets pricier as the house smoulders.'


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
