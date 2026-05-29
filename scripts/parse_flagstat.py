#!/usr/bin/env python3
"""Extract mapped read percentage from `samtools flagstat` output."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


MAPPED_RE = re.compile(r"^\s*\d+\s+\+\s+\d+\s+mapped\s+\((?P<percent>\d+(?:\.\d+)?)%\s*:")


def parse_flagstat_text(text: str) -> float:
    """Return the mapped reads percentage from samtools flagstat text."""
    for line in text.splitlines():
        match = MAPPED_RE.search(line)
        if match:
            return float(match.group("percent"))
    raise ValueError("cannot find mapped reads percentage in flagstat output")


def quality_status(mapped_percent: float, threshold: float = 90.0) -> str:
    """Return assignment status using a strict `> threshold` rule."""
    return "OK" if mapped_percent > threshold else "not OK"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Parse samtools flagstat output and print mapped percentage/status.",
    )
    parser.add_argument("flagstat", type=Path, help="Path to samtools flagstat text file.")
    parser.add_argument("--threshold", type=float, default=90.0, help="OK threshold, default: 90.")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of text.")
    args = parser.parse_args()

    percent = parse_flagstat_text(args.flagstat.read_text())
    status = quality_status(percent, args.threshold)
    if args.json:
        print(json.dumps({"mapped_percent": percent, "threshold": args.threshold, "status": status}))
    else:
        print(f"{percent:.2f}")
        print(status)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
