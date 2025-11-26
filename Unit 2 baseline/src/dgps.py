import numpy as np
import pandas as pd
from scipy.special import expit

def generate_data(n=500, seed=None, scenario="both_correct"):
    if seed is not None:
        np.random.seed(seed)

    X = np.random.normal(0, 1, n)
    A = np.random.binomial(1, expit(0.4 + 0.6 * X))
    Y = 1 + 2 * A + 0.5 * X + np.random.normal(0, 1, n)

    # 误指定版本
    if scenario == "OR_misspecified":
        Y = 1 + 2 * A + 0.5 * np.sign(X) + np.random.normal(0, 1, n)
    elif scenario == "PS_misspecified":
        A = np.random.binomial(1, expit(0.2 - 0.8 * X))

    return pd.DataFrame({"X": X, "A": A, "Y": Y})
