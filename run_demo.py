from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs/audit_summary.csv"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load module: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    check_inputs = load_module(ROOT / "scripts/00_check_inputs.py", "check_inputs")
    orientation = load_module(ROOT / "scripts/01_edge_orientation_features.py", "orientation")
    audit = load_module(ROOT / "scripts/02_audit_from_summary_tables.py", "audit")

    check_inputs.main()
    print("\nSynthetic orientation representation check:")
    print(orientation.example_orientation_summary().to_string(index=False))

    summary = audit.build_audit_summary()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(OUTPUT, index=False)
    print("\nAudit summary:")
    print(summary.to_string(index=False))
    print(f"\nWrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
