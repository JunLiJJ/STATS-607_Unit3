# tests/test_methods.py
import numpy as np
from src.dgps import generate_data
from src.methods import outcome_regression, ipw, doubly_robust

TRUE_ATE = 2.0

def test_estimators_close_to_truth_under_correct_models():
    # 场景：both_correct
    rng = np.random.default_rng(7)
    est = {"OR": [], "IPW": [], "DR": []}
    for i in range(50):  # 多做几次减少偶然波动
        df = generate_data(n=400, seed=int(rng.integers(1, 10_000)), scenario="both_correct")
        est["OR"].append(outcome_regression(df))
        est["IPW"].append(ipw(df))
        est["DR"].append(doubly_robust(df))

    # 允许小误差：0.15 左右
    for k, arr in est.items():
        assert abs(np.mean(arr) - TRUE_ATE) < 0.15, f"{k} mean={np.mean(arr):.3f}"
