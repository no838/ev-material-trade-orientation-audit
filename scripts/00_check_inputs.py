from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    ROOT / "data/example/synthetic_trade_edges.csv",
    ROOT / "data/summary/figure2_direction_erasure_summary.csv",
    ROOT / "data/summary/feature_geometry_summary.csv",
    ROOT / "data/summary/orientation_repair_gate_summary.csv",
    ROOT / "data/summary/salvage_maxstat_null_summary.csv",
]


def main() -> None:
    missing = [str(path.relative_to(ROOT)) for path in REQUIRED_FILES if not path.exists()]
    if missing:
        raise SystemExit("Missing required input files:\n" + "\n".join(missing))
    print("Input check passed.")
    for path in REQUIRED_FILES:
        print(f"- {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
