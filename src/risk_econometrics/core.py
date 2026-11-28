"""Analytics engine for Risk Econometrics.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    returns = [float(v) for v in data["returns"]]
    if len(returns) < 2:
        raise ValueError("at least two returns are required")
    level = float(data.get("confidence", 0.95))
    ordered = sorted(returns)
    index = max(0, int((1 - level) * len(ordered)) - 1)
    var = ordered[index]
    tail = ordered[:index + 1]
    es = statistics.fmean(tail) if tail else var
    mean = statistics.fmean(returns)
    variance = sum((v - mean) ** 2 for v in returns) / len(returns)
    persistence = abs(returns[-1] - mean) / math.sqrt(variance) if variance else 0.0
    return {"var": round(var, 4), "expected_shortfall": round(es, 4),
            "volatility": round(math.sqrt(variance), 4), "z_score": round(persistence, 3),
            "confidence": level}


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    return (f"AI analyst: at {result['confidence']:.0%} confidence the expected shortfall "
            f"is {result['expected_shortfall']}.")
