"""Independent verification for the Avaloka Indian-startup-funding report.

Recomputes every headline number in README.md / report.pdf directly from
data/indian_startup_funding.csv with pandas, so any reader can check the
report without trusting the analysis tool that produced the first pass.

Usage:  python analysis.py [path/to/indian_startup_funding.csv]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "data" / "indian_startup_funding.csv"


def bn(series: pd.Series) -> float:
    return round(float(series.sum()) / 1e9, 2)


def main() -> None:
    df = pd.read_csv(CSV, parse_dates=["announced_date"])
    disclosed = df.dropna(subset=["amount_usd"])
    out: dict = {
        "rows": len(df),
        "date_min": str(df["announced_date"].min().date()),
        "date_max": str(df["announced_date"].max().date()),
        "disclosed_rows": len(disclosed),
        "total_usd_bn": bn(disclosed["amount_usd"]),
        "by_year": [
            {"year": int(y), "deals": int((df["year"] == y).sum()),
             "total_bn": bn(disclosed.loc[disclosed["year"] == y, "amount_usd"]),
             "median_m": float(disclosed.loc[disclosed["year"] == y, "amount_usd"].median() / 1e6)}
            for y in sorted(df["year"].unique())
        ],
    }
    for name, col in [("top_sectors_by_amount", "sector"), ("top_cities_by_amount", "city")]:
        g = df.groupby(col).agg(deals=("round_id", "count"), total=("amount_usd", "sum"))
        out[name] = [{"name": k, "deals": int(r.deals), "total_bn": round(r.total / 1e9, 2)}
                     for k, r in g.sort_values("total", ascending=False).head(8).iterrows()]
    stage = df.groupby("stage").agg(deals=("round_id", "count"), total=("amount_usd", "sum"),
                                     median_amt=("amount_usd", "median"))
    out["stage_stats"] = [{"stage": k, "deals": int(r.deals), "total_bn": round(r.total / 1e9, 2),
                           "median_m": None if pd.isna(r.median_amt) else float(r.median_amt / 1e6)}
                          for k, r in stage.sort_values("deals", ascending=False).iterrows()]
    for label, years in [("sector_share_2020_2021", (2020, 2021)), ("sector_share_2023_2025", (2023, 2025))]:
        sub = disclosed[disclosed["year"].between(*years)]
        share = (sub.groupby("sector")["amount_usd"].sum() / sub["amount_usd"].sum() * 100).sort_values(ascending=False)
        out[label] = [{"sector": k, "share_pct": round(float(v), 1)} for k, v in share.head(8).items()]
    lead = df.dropna(subset=["lead_investor"]).groupby("lead_investor").agg(
        deals=("round_id", "count"), total=("amount_usd", "sum")).sort_values("deals", ascending=False)
    out["top_lead_investors_by_deals"] = [
        {"lead_investor": k, "deals": int(r.deals), "total_bn": round(r.total / 1e9, 2)}
        for k, r in lead.head(10).iterrows()]
    recent = df[df["year"].between(2024, 2025)]["sector"].value_counts()
    prior = df[df["year"].between(2022, 2023)]["sector"].value_counts()
    mom = pd.DataFrame({"recent": recent, "prior": prior}).fillna(0)
    mom["change_pct"] = (mom["recent"] - mom["prior"]) / mom["prior"].replace(0, pd.NA) * 100
    out["sector_momentum_2024_25_vs_2022_23"] = [
        {"sector": k, "recent_deals": int(r.recent), "prior_deals": int(r.prior),
         "change_pct": None if pd.isna(r.change_pct) else round(float(r.change_pct), 1)}
        for k, r in mom.sort_values("recent", ascending=False).head(12).iterrows()]
    top4 = ["Bengaluru", "Mumbai", "Delhi", "Gurugram"]
    out["top4_city_share_pct"] = round(
        float(disclosed[disclosed["city"].isin(top4)]["amount_usd"].sum() / disclosed["amount_usd"].sum() * 100), 1)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
