# STATUS

## What was built

`kdp-trim` — a local-first Python CLI for indie authors choosing Amazon KDP print trim sizes and calculating paperback spine width from page count and paper type.

Files:
- `kdp_trim/calculations.py` — KDP spine factors (white 0.002252, cream 0.0025, groundwood 0.00235, premium color 0.002347, standard color 0.002252 inches per page), spine width rounded up to 0.001 in, cover dimensions with 0.125 in bleed, spine-text eligibility (>79 pages)
- `kdp_trim/storage.py` — local JSON library: add, list, get, remove, CSV export
- `kdp_trim/cli.py` — argparse CLI: spine, cover, sizes, add, list, remove, export; `--storage` flag and `KDP_TRIM_STORAGE` env var
- `kdp_trim/__init__.py`, `pyproject.toml` (console script `kdp-trim`)
- `tests/test_calculations.py`, `tests/test_storage.py`, `tests/test_cli.py` — 23 tests
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `README.md` — Usage section with copy-paste commands, step-by-step beginner walkthrough, credits Asdale Dynamics, LLC
- `idea.md` — quality-gate idea record, VERDICT: BUILD
- `STATUS.md` — this file
- `.gitignore`

## How to run

```bash
pip install -e .
kdp-trim spine 300 white
kdp-trim cover 6x9 300 white
kdp-trim add "The Massive AI Manual" 300 white 6x9
kdp-trim list
kdp-trim export books.csv
```

Without installing: `python3 -m kdp_trim.cli <command> ...`

## Verification results

- `python3 -m pytest`: 23 passed, offline
- Manual CLI smoke test: spine, cover, add, list, export all ran correctly (spine 300pp white = 0.676 in; 6x9x300 white cover = 12.926 x 9.25 in)
- Editable install in an isolated venv works; `kdp-trim` entry point available
- No stubs, TODOs, or placeholder content; no secrets or API keys in any file

## Known gaps

- Trim-size page ranges are approximate (same min/max shown for all sizes); true KDP maximums vary by trim, ink, and paper
- KDP paperbacks only; no hardcover, IngramSpark, or Lulu support
- No GUI; CLI only
- `--version` flag not implemented
