from __future__ import annotations

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
SUMMARY = ROOT / "data/summary"


def direction_erasure_summary() -> dict[str, float | int]:
    df = pd.read_csv(SUMMARY / "figure2_direction_erasure_summary.csv")
    directional = df[df["predictor_class"] == "directional"].copy()
    mass = directional[directional["layer"] == "mass"]
    value = directional[directional["layer"] == "value"]
    undirected = df[df["predictor_class"] == "undirected"]
    return {
        "direction_erasure_mass_mean_loss": round(float(mass["delta_auroc_orig_minus_sym"].mean()), 3),
        "direction_erasure_mass_positive": int((mass["delta_auroc_orig_minus_sym"] > 0).sum()),
        "direction_erasure_mass_cases": int(len(mass)),
        "direction_erasure_value_original_mean": round(float(value["test_auroc_original"].mean()), 3),
        "direction_erasure_value_symmetrized_mean": round(float(value["test_auroc_symmetrized"].mean()), 3),
        "direction_erasure_value_mean_loss": round(float(value["delta_auroc_orig_minus_sym"].mean()), 3),
        "direction_erasure_value_positive": int((value["delta_auroc_orig_minus_sym"] > 0).sum()),
        "direction_erasure_value_cases": int(len(value)),
        "undirected_max_abs_loss": round(float(undirected["delta_auroc_orig_minus_sym"].abs().max()), 6),
    }


def orientation_repair_summary() -> dict[str, float]:
    df = pd.read_csv(SUMMARY / "orientation_repair_gate_summary.csv")
    out = {}
    for _, row in df.iterrows():
        key = str(row["variant_id"])
        out[f"{key}_auroc"] = round(float(row["observed_auroc"]), 3)
        out[f"{key}_top20_precision"] = round(float(row["observed_top20_precision"]), 3)
    return out


def feature_geometry_summary() -> dict[str, float]:
    df = pd.read_csv(SUMMARY / "feature_geometry_summary.csv")
    directional = df[df["feature_type"] == "directional"]
    undirected = df[df["feature_type"] == "undirected"]
    repaired = directional[directional["variant_id"] == "trade_flow_raw_rebuilt"]
    reporter = directional[directional["variant_id"] == "reporter_partner_raw_rebuilt"]
    return {
        "feature_geometry_reporter_partner_median_spearman": round(float(reporter["spearman"].median()), 3),
        "feature_geometry_physical_flow_median_spearman": round(float(repaired["spearman"].median()), 3),
        "feature_geometry_physical_flow_min_spearman": round(float(repaired["spearman"].min()), 3),
        "feature_geometry_undirected_median_spearman": round(float(undirected["spearman"].median()), 3),
    }


def salvage_null_summary() -> dict[str, float | int]:
    df = pd.read_csv(SUMMARY / "salvage_maxstat_null_summary.csv")
    observed_li_auroc = 0.8481481481481481
    # Conservative finite-sample permutation p-value used in the manuscript audit.
    exceedances = int((df["max_test_auroc_null"] >= observed_li_auroc).sum())
    p_value = (exceedances + 1) / (len(df) + 1)
    return {
        "salvage_lithium_observed_auroc": round(observed_li_auroc, 3),
        "salvage_maxstat_p": round(p_value, 3),
        "salvage_null_replicates": int(len(df)),
    }


def build_audit_summary() -> pd.DataFrame:
    records = []
    for section, values in [
        ("direction_erasure", direction_erasure_summary()),
        ("orientation_repair", orientation_repair_summary()),
        ("feature_geometry", feature_geometry_summary()),
        ("salvage_null", salvage_null_summary()),
    ]:
        for metric, value in values.items():
            records.append({"section": section, "metric": metric, "value": value})
    return pd.DataFrame(records)


if __name__ == "__main__":
    print(build_audit_summary().to_string(index=False))
