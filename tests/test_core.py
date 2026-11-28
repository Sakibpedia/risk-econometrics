"""Tests for Risk Econometrics.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from risk_econometrics.core import ai_insight, analyze

SAMPLE = {'returns': [0.01, -0.02, 0.005, -0.03, 0.02, -0.01], 'confidence': 0.95}


def test_analyze_returns_a_dictionary():
    result = analyze(SAMPLE)
    assert isinstance(result, dict)
    assert result


def test_insight_is_readable():
    result = analyze(SAMPLE)
    insight = ai_insight(result)
    assert "AI analyst" in insight
    assert len(insight) > 20
