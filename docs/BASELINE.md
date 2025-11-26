# Baseline Performance Documentation

## 1. Total Runtime

**Total runtime: 51.71 seconds** for 1,500 simulations (3 scenarios × 500 each)

## 2. Profiler Results

Using cProfile, the main bottlenecks identified:

| Function | Time | % of Total |
|----------|------|------------|
| `patsy._do_highlevel_design` | 42.14s | 81.5% |
| `patsy.build_design_matrices` | 36.76s | 71.1% |
| `statsmodels.from_formula` | 24.37s | 47.1% |

**Key Finding**: 81.5% of time is spent on formula parsing, not actual computation.

## 3. Computational Complexity

Tested runtime vs sample size (50 simulations each):

| n | Runtime |
|---|---------|
| 100 | 0.677s |
| 200 | 0.687s |
| 500 | 0.702s |
| 1000 | 0.735s |
| 2000 | 0.799s |

**Estimated complexity**: O(n^0.05) ≈ O(1)

Runtime is nearly constant because overhead dominates computation.

![Complexity Analysis](../results/figures/complexity_analysis.png)

## 4. Numerical Stability

| Condition | Result |
|-----------|--------|
| Normal operation | ✓ No warnings |
| Small samples (n=20) | ✓ Stable |
| Large samples (n=5000) | ✓ Stable |
| Perfect separation | ⚠ 142 overflow warnings |

The simulation is stable under normal conditions.