# src/simulation.py
from src.dgps import generate_data
from src.methods import outcome_regression, ipw, doubly_robust
import pandas as pd

def run_sim(nsim=500, n=500, scenario="both_correct"):
    rows = []
    for i in range(nsim):
        df = generate_data(n=n, seed=i, scenario=scenario)
        rows.append({
            "scenario": scenario,
            "OR": outcome_regression(df),
            "IPW": ipw(df),
            "DR": doubly_robust(df)
        })
    return pd.DataFrame(rows)

if __name__ == "__main__":
    out = []
    for sc in ["both_correct", "OR_misspecified", "PS_misspecified"]:
        out.append(run_sim(nsim=500, n=500, scenario=sc))
    res = pd.concat(out, ignore_index=True)
    res.to_csv("results/raw/estimates.csv", index=False)
    print(res.groupby("scenario")[["OR","IPW","DR"]].mean())
