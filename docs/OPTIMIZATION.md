# Optimization Documentation

## Summary

Achieved **33x speedup** by implementing two optimization categories.

| Metric | Baseline | Optimized |
|--------|----------|-----------|
| Runtime | 4.35s | 0.13s |
| Speedup | 1x | **33x** |

---

## Optimization 1: Algorithmic Improvements

### Problem
81.5% of runtime spent on statsmodels formula parsing (`smf.ols('Y ~ A + X')`).

### Solution
Replace with direct matrix operations.

### Code Comparison

**Before:**
```python
model = smf.ols('Y ~ A + X', data=df).fit()
mu1 = model.predict(df.assign(A=1))
```

**After:**
```python
design = np.column_stack([np.ones(n), A, X])
beta = np.linalg.solve(design.T @ design, design.T @ Y)
```

### Impact
~25x speedup from eliminating formula parsing overhead.

### Trade-offs
- Code is slightly more complex
- Less flexible than formula interface

---

## Optimization 2: Array Programming

### Problem
Python loop processes simulations one at a time.

### Solution
Vectorized batch processing with NumPy.

### Code Comparison

**Before:**
```python
for i in range(nsim):
    df = generate_data(n=n, seed=i)
    results.append(estimator(df))
```

**After:**
```python
data = generate_data_batch(n=n, nsim=nsim)  # shape: (nsim, n)
estimates = estimators_batch(data['X'], data['A'], data['Y'])
```

### Impact
Additional ~2x speedup from reduced loop overhead.

### Trade-offs
- Higher memory usage (all simulations in memory)

---

## Profiling Evidence

![Performance Comparison](../results/figures/performance_comparison.png)

---

## Lessons Learned

**Best ROI**: Eliminating formula parsing (~25x speedup for moderate effort)

**Surprise**: Only 15% of baseline time was actual computation; 85% was overhead.

**Not worth it**: Micro-optimizations like custom Newton-Raphson (<5% improvement).