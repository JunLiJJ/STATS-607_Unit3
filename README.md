# Unit 3: High-Performance Simulation Study

**STATS 607 - University of Michigan**  
*November 25, 2025*

## Overview

This project optimizes the Unit 2 simulation study of doubly robust estimators for computational efficiency and numerical stability. The optimization achieves a **33x speedup** over the baseline implementation.

## Project Structure

```
Unit 3/
├── docs/
│   ├── BASELINE.md           # Baseline performance analysis
│   └── OPTIMIZATION.md       # Optimization implementation report
├── src/
│   ├── profile_baseline.py   # Runtime profiling script
│   ├── complexity_analysis.py # Computational complexity analysis
│   ├── stability_check.py    # Numerical stability checks
│   ├── benchmark.py          # Performance comparison
│   ├── dgps_optimized.py     # Optimized data generation
│   ├── methods_optimized.py  # Optimized estimators
│   └── simulation_optimized.py # Optimized simulation runner
├── tests/
│   └── test_regression.py    # Regression tests
├── results/
│   ├── raw/                  # Raw output data
│   └── figures/              # Visualization plots
├── Unit 2 baseline/          # Original simulation code
├── Makefile                  # Build automation
└── README.md                 # This file
```

## Quick Start

### Run All Analyses
```bash
make all
```

### Individual Targets
```bash
make profile         # Run profiling on baseline simulation
make complexity      # Run computational complexity analysis
make benchmark       # Compare baseline vs optimized performance
make stability-check # Check for numerical warnings
make test            # Run regression tests
```

## Key Results

### Performance Improvement

| Metric | Baseline | Optimized | Improvement |
|--------|----------|-----------|-------------|
| Runtime (300 sims) | 4.35s | 0.13s | **33x faster** |
| Simulations/second | 69 | 2,278 | **33x increase** |

### Optimization Categories Implemented

1. **Algorithmic Improvements**: Replaced statsmodels formula interface with direct matrix operations
2. **Array Programming**: Vectorized batch processing using NumPy

### Numerical Accuracy

All regression tests pass. Maximum difference between baseline and optimized results: 0.017 (within Monte Carlo variance).

## Requirements Checklist

- [x] **1. Document Baseline Performance** (`docs/BASELINE.md`)
  - [x] Total runtime of simulation study
  - [x] Profiler results showing main bottlenecks
  - [x] Computational complexity analysis
  - [x] Numerical warnings/convergence issues

- [x] **2. Optimization Implementation**
  - [x] Algorithmic Improvements (formula elimination)
  - [x] Array Programming (vectorization)

- [x] **3. Optimization Documentation** (`docs/OPTIMIZATION.md`)
  - [x] Problem identified for each optimization
  - [x] Solution implemented
  - [x] Code comparison (before/after)
  - [x] Performance impact
  - [x] Trade-offs
  - [x] Profiling evidence
  - [x] Lessons learned

- [x] **4. Updated Makefile**
  - [x] `make profile`
  - [x] `make complexity`
  - [x] `make benchmark`
  - [x] `make stability-check`

- [x] **5. Performance Comparison Visualization**
  - [x] `results/figures/performance_comparison.png`
  - [x] `results/figures/complexity_analysis.png`

- [x] **6. Regression Tests** (`tests/test_regression.py`)
  - [x] Result validation
  - [x] Edge case testing

## Documentation

- **Baseline Analysis**: See `docs/BASELINE.md` for detailed profiling results
- **Optimization Report**: See `docs/OPTIMIZATION.md` for implementation details and lessons learned

## Running the Optimized Simulation

```python
from src.dgps_optimized import generate_data_batch
from src.methods_optimized import run_estimators_batch

# Generate data for 500 simulations
data = generate_data_batch(n=500, nsim=500, scenario="both_correct", seed=42)

# Run all estimators
estimates = run_estimators_batch(data['X'], data['A'], data['Y'])

print(f"OR mean: {estimates['OR'].mean():.4f}")
print(f"IPW mean: {estimates['IPW'].mean():.4f}")
print(f"DR mean: {estimates['DR'].mean():.4f}")
```

## License

This project is for educational purposes as part of STATS 607 at the University of Michigan.