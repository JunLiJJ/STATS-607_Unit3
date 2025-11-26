# src/plot_results.py
import pandas as pd
import matplotlib.pyplot as plt

tab = pd.read_csv("results/raw/summary.csv")

def melt_metric(metric):
    cols = [c for c in tab.columns if c.endswith(metric)]
    plotdf = tab.melt(id_vars="scenario", value_vars=cols,
                      var_name="method", value_name=metric)
    plotdf["method"] = plotdf["method"].str.replace(f"_{metric}", "")
    return plotdf

for metric in ["Bias", "MSE"]:
    plotdf = melt_metric(metric)
    for sc in plotdf["scenario"].unique():
        sub = plotdf[plotdf["scenario"] == sc]

        y = sub[metric].to_numpy()
        ymin, ymax = y.min(), y.max()
        # 给上下各加 15% 的留白；如果上界<=0（比如 Bias 全是负的），强制上界留一点空间
        rng = max(1e-9, ymax - ymin)
        pad = 0.05 * rng
        upper = ymax + pad
        if upper <= 0:
            upper = 0.05  # 上界至少留一点可见空间

        plt.figure()
        plt.bar(sub["method"], y)
        plt.title(f"{metric} by method — {sc}")
        plt.ylabel(metric)
        plt.xlabel("Method")
        plt.ylim(ymin - pad, upper)  # ← 调高上界
        plt.tight_layout()
        plt.savefig(f"results/figures/{metric}_{sc}.png", dpi=200)
        plt.close()

print("Saved figures to results/figures/")
