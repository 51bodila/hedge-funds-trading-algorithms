"""Draw the README pictures again: python scripts/pictures.py   (needs Node.js and Playwright)"""
import json
import subprocess
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"


def rows(market):
    out = []
    for file, key in ((f"{market}.csv", "formula"), (f"rules_{market}.csv", "rule")):
        t = pd.read_csv(RESULTS / file, dtype={key: str})
        for _, r in t.iterrows():
            out.append({"id": r[key], "name": r.get("name", f"Formula {r[key]}"), "before": r.return_per_year_before_fees,
                        "after": r.return_per_year_after_fees, "traded": r.traded_per_day})
    return out


hold = {"crypto": -0.0260, "stocks": 0.1051}  # equal money in every ticker on the first day, never sold
(HERE / "data.js").write_text(
    f"const CRYPTO = {json.dumps(rows('crypto_2023_2026'))};\nconst STOCKS = {json.dumps(rows('us_stocks_2014_2018'))};\n"
    f"const HOLD = {json.dumps(hold)};\n", encoding="utf-8")
subprocess.run(["node", str(HERE / "render.js")], check=True)
