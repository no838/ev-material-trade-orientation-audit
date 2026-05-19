from __future__ import annotations

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "data/example/synthetic_trade_edges.csv"


def exact_symmetrize(edges: pd.DataFrame) -> pd.DataFrame:
    """Remove ordered imbalance while retaining bilateral pair scale."""
    df = edges.copy()
    pair_cols = ["month", "stage", "layer"]
    df["country_i"] = df[["reporter", "partner"]].min(axis=1)
    df["country_j"] = df[["reporter", "partner"]].max(axis=1)
    pair_cols += ["country_i", "country_j"]
    pair_scale = df.groupby(pair_cols, as_index=False)["weight"].sum()
    pair_scale["sym_weight_each_direction"] = pair_scale["weight"] / 2.0
    return pair_scale


def reporter_partner_matrix(edges: pd.DataFrame) -> pd.DataFrame:
    """Keep the database reporter-partner order as observed."""
    return edges.rename(columns={"reporter": "source", "partner": "target"})[
        ["month", "source", "target", "stage", "layer", "weight"]
    ]


def repaired_physical_flow_matrix(edges: pd.DataFrame) -> pd.DataFrame:
    """Orient synthetic example edges from exporter to importer when trade_flow is known."""
    rows = []
    for row in edges.to_dict("records"):
        if row["trade_flow"] == "export":
            source, target = row["reporter"], row["partner"]
        elif row["trade_flow"] == "import":
            source, target = row["partner"], row["reporter"]
        else:
            source, target = row["reporter"], row["partner"]
        rows.append(
            {
                "month": row["month"],
                "source": source,
                "target": target,
                "stage": row["stage"],
                "layer": row["layer"],
                "weight": row["weight"],
            }
        )
    return pd.DataFrame(rows)


def example_orientation_summary() -> pd.DataFrame:
    edges = pd.read_csv(EXAMPLE)
    observed = reporter_partner_matrix(edges)
    repaired = repaired_physical_flow_matrix(edges)
    sym = exact_symmetrize(edges)
    return pd.DataFrame(
        [
            {"representation": "reporter_partner", "rows": len(observed), "total_weight": observed["weight"].sum()},
            {"representation": "repaired_physical_flow", "rows": len(repaired), "total_weight": repaired["weight"].sum()},
            {"representation": "exact_symmetrized_pairs", "rows": len(sym), "total_weight": sym["weight"].sum()},
        ]
    )


if __name__ == "__main__":
    print(example_orientation_summary().to_string(index=False))
