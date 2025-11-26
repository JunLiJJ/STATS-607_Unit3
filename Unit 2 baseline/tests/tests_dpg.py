# tests/test_dgp.py
import numpy as np
import pandas as pd
from src.dgps import generate_data

def test_dgp_shape_and_columns():
    df = generate_data(n=200, seed=42, scenario="both_correct")
    assert set(["X", "A", "Y"]).issubset(df.columns)
    assert len(df) == 200
    assert df["A"].isin([0, 1]).all()

def test_assignment_not_degenerate():
    df = generate_data(n=5000, seed=1, scenario="both_correct")
    p = df["A"].mean()
    # 既不是全 0/全 1，也不过于极端（这阈值和你的 DGP 系数匹配）
    assert 0.05 < p < 0.95

def test_reproducibility_same_seed():
    df1 = generate_data(n=300, seed=123, scenario="both_correct")
    df2 = generate_data(n=300, seed=123, scenario="both_correct")
    pd.testing.assert_frame_equal(df1, df2, check_dtype=False)
