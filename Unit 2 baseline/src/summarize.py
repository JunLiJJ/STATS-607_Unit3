# src/summarize.py
import pandas as pd
import numpy as np

TRUE_ATE = 2.0
df = pd.read_csv("results/raw/estimates.csv")

def summarize(group):
    s = {}
    for m in ["OR","IPW","DR"]:
        est = group[m].values
        s[f"{m}_Bias"] = est.mean() - TRUE_ATE
        s[f"{m}_MSE"]  = np.mean((est - TRUE_ATE)**2)
        # 正态近似 95% CI 覆盖率（用样本方差/√n 近似标准误）
        se = est.std(ddof=1)
        ci_lo = est - 1.96*se
        ci_hi = est + 1.96*se
        s[f"{m}_Cover"] = np.mean((ci_lo <= TRUE_ATE) & (ci_hi >= TRUE_ATE))
    return pd.Series(s)

tab = df.groupby("scenario").apply(summarize).reset_index()
tab.to_csv("results/raw/summary.csv", index=False)
print(tab.round(3))
