import numpy as np
import pandas as pd

def evaluate(estimates, true_ate=2.0):
    df = pd.DataFrame(estimates)
    for col in df.columns:
        bias = df[col].mean() - true_ate
        mse = ((df[col]-true_ate)**2).mean()
        se = df[col].std()
        print(f"{col}: Bias={bias:.3f}, MSE={mse:.3f}, SE={se:.3f}")
