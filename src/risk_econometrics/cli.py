"""Command line interface for Risk Econometrics.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import ai_insight, analyze


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="risk-econometrics", description="Value-at-risk, expected shortfall and volatility persistence.")
    parser.add_argument("input", type=Path, help="Path to a JSON input file")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON only")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    result = analyze(data)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Risk Econometrics — analysis result")
        print(json.dumps(result, indent=2))
        print(ai_insight(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
