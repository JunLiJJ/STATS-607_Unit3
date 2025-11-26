# tests/test_output_validity_and_repro.py
import numpy as np
from src.dgps import generate_data
from src.methods import outcome_regression, ipw, doubly_robust

def test_estimates_in_reasonable_range():
    df = generate_data(n=600, seed=2024, scenario="both_correct")
    or_est = outcome_regression(df)
    ipw_est = ipw(df)
    dr_est  = doubly_robust(df)
    # 在这个 DGP 下，ATE=2，估计一般在 [-1, 5] 这种宽松范围内
    for v in [or_est, ipw_est, dr_est]:
        assert -1.0 < v < 5.0

def test_single_run_reproducible_with_fixed_seed():
    df1 = generate_data(n=500, seed=999, scenario="OR_misspecified")
    df2 = generate_data(n=500, seed=999, scenario="OR_misspecified")
    from src.methods import outcome_regression
    e1 = outcome_regression(df1)
    e2 = outcome_regression(df2)
    assert e1 == e2
