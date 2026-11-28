# Risk Econometrics

**AI-assisted econometric analysis, in one command.**

Risk Econometrics is a focused analytical tool that turns economic data into structured results
and a plain-language interpretation. It ships as a Python package and as a standalone
Windows executable, so analysts can use it from a terminal, a script, or a spreadsheet
export without installing Python.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com> — MIT License.

## What it does

Value-at-risk, expected shortfall and volatility persistence.

The analytical engine is deterministic and auditable; the `ai_insight` layer is a
rules-based analyst that explains the result in ordinary language. No API key,
network connection or cloud service is required.

## Installation

From source:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
risk-econometrics input.json
```

From the Windows executable:

```powershell
.\dist\risk-econometrics.exe input.json
```

## Input

Pass a JSON file. For this tool the expected shape is:

```json
{
  "returns": [
    0.01,
    -0.02,
    0.005,
    -0.03,
    0.02,
    -0.01
  ],
  "confidence": 0.95
}
```

## Use cases

### 1. Quick analyst briefing
Save the sample above as `input.json`, run `risk-econometrics input.json`, and paste the
printed JSON and `AI analyst:` line into a memo. The structured result is stable
enough to diff between reporting periods.

### 2. Automated reporting pipeline
Use `--json` to emit only machine-readable output, then redirect it into a
CSV/dashboard builder:

```powershell
risk-econometrics input.json --json > result.json
```

Because the tool exits 0 on success and writes diagnostics to stderr, it can be
scheduled with Task Scheduler or a CI job.

### 3. Scenario comparison
Copy the input, change one assumption (for example a tax rate, interest rate or
price), run both files, and compare the JSON fields. The narrative line makes the
economic meaning of the change explicit for non-technical reviewers.

### 4. Teaching and auditing
Every number is computed locally by a small, readable function in
`src/risk_econometrics/core.py`. Students can inspect the formula, perturb the data and see
both the statistic and its interpretation, which makes the tool suitable for
classroom demonstrations and audit trails.

## Files

- `src/risk_econometrics/core.py` — analytical engine and insight generator
- `src/risk_econometrics/cli.py` — command line interface
- `tests/test_core.py` — smoke tests
- `docs/hero.png` — product illustration
- `docs/demo.mp4` — short product demonstration
- `dist/risk-econometrics.exe` — Windows standalone executable

## License

MIT. Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>.
