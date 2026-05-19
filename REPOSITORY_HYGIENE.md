# Repository hygiene check

Date: 2026-05-19

## Scope

This release is an illustrative code repository for the EV material-trade
edge-orientation audit manuscript. It is intentionally lightweight and excludes
raw Comtrade records and full analysis-ready tables.

## Checks

- README includes scope, quick start, layout, interpretation boundary and data policy.
- `requirements.txt` declares the minimal runtime dependencies.
- Scripts use paths relative to the repository root.
- `.gitignore` excludes raw data, intermediate data, document exports, figures, logs, archives, credentials and local environments.
- `scripts/00_check_inputs.py` fails loudly if required summary/source tables are missing.
- `run_demo.py` writes `outputs/audit_summary.csv`.

## Release verdict

Suitable for public GitHub upload as an illustrative code repository.
Do not describe it as a complete raw-data reproduction package.
