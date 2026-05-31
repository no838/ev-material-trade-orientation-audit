# From trade-network diagnostics to resource policy: auditing edge orientation in electric-vehicle material trade networks

This repository reproduces manuscript-level audit figures and reported summary diagnostics from deposited source tables for the manuscript:

**From trade-network diagnostics to resource policy: auditing edge orientation in electric-vehicle material trade networks**

The repository documents the core audit logic used in the manuscript:

- exact symmetrization as a direction-erasure control;
- comparison of direction-sensitive diagnostics against undirected controls;
- reporter-partner versus repaired physical-flow gate summaries;
- max-stat null interpretation for candidate salvage tests.

## Scope

This is a manuscript-level reproduction repository. It is not a redistribution
of raw bilateral trade records. The raw records are subject to the United
Nations Comtrade access terms and are therefore excluded.

Manuscript-level source tables, summary diagnostics and figure-generation inputs
are archived in data repositories (Mendeley Data / Zenodo records referenced by
the manuscript package). This code repository reproduces manuscript-level
diagnostics from those deposited tables.

The files under `data/summary/` are manuscript-level summary/source tables used
to reproduce reported diagnostic values. The file under `data/example/` is
synthetic and is included only to demonstrate edge-orientation operations.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/00_check_inputs.py
python run_demo.py
```

Expected output:

```text
direction_erasure_mass_mean_loss = 0.235
direction_erasure_mass_positive = 8/8
direction_erasure_value_mean_loss = 0.187
direction_erasure_value_positive = 9/9
orientation_repair_reporter_partner_auroc = 0.941
orientation_repair_physical_flow_auroc = 0.619
salvage_maxstat_p = 0.226
```

The command also writes `outputs/audit_summary.csv`.

## Repository layout

```text
data/
  example/
    synthetic_trade_edges.csv
  summary/
    figure2_direction_erasure_summary.csv
    feature_geometry_summary.csv
    orientation_repair_gate_summary.csv
    salvage_maxstat_null_summary.csv
scripts/
  00_check_inputs.py
  01_edge_orientation_features.py
  02_audit_from_summary_tables.py
run_demo.py
requirements.txt
```

## Interpretation boundary

The code supports the manuscript's bounded interpretation:

- direction-sensitive trade diagnostics can contain stress-relevant asymmetry;
- reporter-partner orientation can reproduce the historical diagnostic;
- repaired physical-flow orientation weakens the upstream-to-midstream claim;
- lithium/material salvage remains hypothesis-generating after max-stat null correction.

The code does not establish physical propagation, operational early warning,
rerouting, or substitutability loss.

## Data policy

Do not commit raw Comtrade files, full analysis-ready tables, local cache files,
credentials, API keys, or private intermediate outputs to this repository.
