"""
Optimized Simulation Study

Combines all optimizations:
1. Algorithmic Improvements: Direct matrix operations
2. Array Programming: Vectorized batch processing
"""
import numpy as np
import pandas as pd
import time
from .dgps_optimized import generate_data_batch
from .methods_optimized import run_estimators_batch

def run_simulation_optimized(nsim: int = 500, n: int = 500, 
                              scenarios: list = None, seed: int = 42) -> pd.DataFrame:
    """
    Run the complete optimized simulation study.
    
    Args:
        nsim: Number of simulations per scenario
        n: Sample size per simulation
        scenarios: List of scenario names (default: all three)
        seed: Random seed for reproducibility
        
    Returns:
        DataFrame with columns: scenario, OR, IPW, DR
    """
    if scenarios is None:
        scenarios = ["both_correct", "OR_misspecified", "PS_misspecified"]
    
    print("=" * 60)
    print("OPTIMIZED SIMULATION STUDY")
    print("=" * 60)
    print(f"Parameters: {nsim} simulations × {n} observations × {len(scenarios)} scenarios")
    print()
    
    overall_start = time.time()
    all_results = []
    
    for i, scenario in enumerate(scenarios):
        print(f"Running scenario: {scenario}")
        scenario_start = time.time()
        
        # Generate all data for this scenario at once
        scenario_seed = seed + i * 10000 if seed is not None else None
        data = generate_data_batch(n=n, nsim=nsim, scenario=scenario, seed=scenario_seed)
        
        # Run all estimators
        estimates = run_estimators_batch(data['X'], data['A'], data['Y'])
        
        # Create results DataFrame
        result = pd.DataFrame({
            'scenario': [scenario] * nsim,
            'OR': estimates['OR'],
            'IPW': estimates['IPW'],
            'DR': estimates['DR']
        })
        all_results.append(result)
        
        scenario_time = time.time() - scenario_start
        print(f"  Completed in {scenario_time:.2f} seconds")
    
    # Combine all results
    combined = pd.concat(all_results, ignore_index=True)
    
    total_time = time.time() - overall_start
    total_sims = len(scenarios) * nsim
    
    print()
    print("=" * 60)
    print("SIMULATION COMPLETE")
    print("=" * 60)
    print(f"Total time: {total_time:.2f} seconds")
    print(f"Total simulations: {total_sims}")
    print(f"Simulations per second: {total_sims/total_time:.1f}")
    
    return combined


if __name__ == "__main__":
    # Run the simulation
    results = run_simulation_optimized(nsim=500, n=500, seed=42)
    
    # Save results
    results.to_csv("results/raw/estimates_optimized.csv", index=False)
    
    # Print summary
    print("\nResults Summary (Mean Estimates):")
    print("-" * 40)
    summary = results.groupby("scenario")[["OR", "IPW", "DR"]].mean()
    print(summary.round(6))
