"""
Benchmark: Compare Baseline vs Optimized Performance
"""
import sys
import os
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import importlib.util

# Setup paths
UNIT3_PATH = '/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3'
BASELINE_PATH = os.path.join(UNIT3_PATH, 'Unit 2 baseline')

def run_baseline_benchmark(nsim=100, n=500):
    """Run and time baseline simulation"""
    # Setup for baseline
    sys.path.insert(0, BASELINE_PATH)
    original_dir = os.getcwd()
    os.chdir(BASELINE_PATH)
    
    from src.simulation import run_sim
    
    print("Running BASELINE simulation...")
    start_time = time.time()
    
    results = []
    for scenario in ["both_correct", "OR_misspecified", "PS_misspecified"]:
        result = run_sim(nsim=nsim, n=n, scenario=scenario)
        results.append(result)
    
    baseline_time = time.time() - start_time
    baseline_results = pd.concat(results, ignore_index=True)
    
    os.chdir(original_dir)
    
    print(f"  Time: {baseline_time:.2f} seconds")
    print(f"  Simulations/sec: {3*nsim/baseline_time:.1f}")
    
    return baseline_results, baseline_time


def run_optimized_benchmark(nsim=100, n=500):
    """Run and time optimized simulation"""
    print("\nRunning OPTIMIZED simulation...")
    
    # Import modules directly using relative import workaround
    import importlib.util
    
    # Load dgps_optimized
    spec = importlib.util.spec_from_file_location("dgps_optimized", 
        os.path.join(UNIT3_PATH, "src/dgps_optimized.py"))
    dgps_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dgps_mod)
    generate_data_batch = dgps_mod.generate_data_batch
    
    # Load methods_optimized
    spec = importlib.util.spec_from_file_location("methods_optimized",
        os.path.join(UNIT3_PATH, "src/methods_optimized.py"))
    methods_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(methods_mod)
    run_estimators_batch = methods_mod.run_estimators_batch
    
    start_time = time.time()
    
    scenarios = ["both_correct", "OR_misspecified", "PS_misspecified"]
    all_results = []
    
    for i, scenario in enumerate(scenarios):
        # Generate data
        data = generate_data_batch(n=n, nsim=nsim, scenario=scenario, seed=42 + i*10000)
        
        # Run estimators
        estimates = run_estimators_batch(data['X'], data['A'], data['Y'])
        
        # Create DataFrame
        result = pd.DataFrame({
            'scenario': [scenario] * nsim,
            'OR': estimates['OR'],
            'IPW': estimates['IPW'],
            'DR': estimates['DR']
        })
        all_results.append(result)
    
    optimized_results = pd.concat(all_results, ignore_index=True)
    optimized_time = time.time() - start_time
    
    print(f"  Time: {optimized_time:.2f} seconds")
    print(f"  Simulations/sec: {3*nsim/optimized_time:.1f}")
    
    return optimized_results, optimized_time


def compare_results(baseline_results, optimized_results):
    """Compare numerical accuracy between implementations"""
    print("\n" + "=" * 60)
    print("NUMERICAL COMPARISON")
    print("=" * 60)
    
    baseline_means = baseline_results.groupby("scenario")[["OR", "IPW", "DR"]].mean()
    optimized_means = optimized_results.groupby("scenario")[["OR", "IPW", "DR"]].mean()
    
    print("\nBaseline means:")
    print(baseline_means.round(4))
    
    print("\nOptimized means:")
    print(optimized_means.round(4))
    
    # Calculate differences
    diff = (optimized_means - baseline_means).abs()
    print("\nAbsolute differences:")
    print(diff.round(6))
    
    max_diff = diff.max().max()
    print(f"\nMaximum difference: {max_diff:.6f}")
    
    # Check if results are within tolerance
    if max_diff < 0.1:
        print("✓ Results are numerically consistent (max diff < 0.1)")
        return True
    else:
        print("⚠ Large differences detected")
        return False


def create_performance_plot(baseline_time, optimized_time, nsim):
    """Create performance comparison visualization"""
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    
    # Plot 1: Bar chart of total time
    ax1 = axes[0]
    methods = ['Baseline', 'Optimized']
    times = [baseline_time, optimized_time]
    colors = ['#e74c3c', '#27ae60']
    
    bars = ax1.bar(methods, times, color=colors, edgecolor='black', linewidth=1.5)
    ax1.set_ylabel('Runtime (seconds)', fontsize=12)
    ax1.set_title('Total Runtime Comparison', fontsize=14)
    
    # Add value labels
    for bar, t in zip(bars, times):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                f'{t:.2f}s', ha='center', fontsize=11, fontweight='bold')
    
    ax1.set_ylim(0, max(times) * 1.3)
    
    # Plot 2: Speedup factor
    ax2 = axes[1]
    speedup = baseline_time / optimized_time
    ax2.bar(['Speedup'], [speedup], color='#3498db', edgecolor='black', linewidth=1.5)
    ax2.axhline(y=1, color='gray', linestyle='--', alpha=0.7)
    ax2.set_ylabel('Speedup Factor (x)', fontsize=12)
    ax2.set_title('Performance Improvement', fontsize=14)
    ax2.text(0, speedup + 0.3, f'{speedup:.1f}x', ha='center', fontsize=14, fontweight='bold')
    ax2.set_ylim(0, speedup * 1.4)
    
    # Plot 3: Simulations per second
    ax3 = axes[2]
    total_sims = 3 * nsim
    sps = [total_sims/baseline_time, total_sims/optimized_time]
    bars = ax3.bar(methods, sps, color=colors, edgecolor='black', linewidth=1.5)
    ax3.set_ylabel('Simulations per Second', fontsize=12)
    ax3.set_title('Throughput Comparison', fontsize=14)
    
    for bar, s in zip(bars, sps):
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
                f'{s:.0f}', ha='center', fontsize=11, fontweight='bold')
    
    ax3.set_ylim(0, max(sps) * 1.3)
    
    plt.tight_layout()
    plt.savefig(os.path.join(UNIT3_PATH, 'results/figures/performance_comparison.png'),
                dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"\nPlot saved to results/figures/performance_comparison.png")


def run_benchmark():
    """Run complete benchmark comparison"""
    print("=" * 60)
    print("BENCHMARK: BASELINE vs OPTIMIZED")
    print("=" * 60)
    
    nsim = 100
    n = 500
    print(f"Parameters: {nsim} simulations × {n} observations × 3 scenarios")
    print()
    
    # Run baseline
    baseline_results, baseline_time = run_baseline_benchmark(nsim, n)
    
    # Run optimized
    optimized_results, optimized_time = run_optimized_benchmark(nsim, n)
    
    # Compare results
    is_consistent = compare_results(baseline_results, optimized_results)
    
    # Performance summary
    speedup = baseline_time / optimized_time
    print("\n" + "=" * 60)
    print("PERFORMANCE SUMMARY")
    print("=" * 60)
    print(f"Baseline time:  {baseline_time:.2f} seconds")
    print(f"Optimized time: {optimized_time:.2f} seconds")
    print(f"Speedup:        {speedup:.1f}x faster")
    print(f"Time saved:     {baseline_time - optimized_time:.2f} seconds ({(1-1/speedup)*100:.1f}%)")
    
    # Create visualization
    create_performance_plot(baseline_time, optimized_time, nsim)
    
    return {
        'baseline_time': baseline_time,
        'optimized_time': optimized_time,
        'speedup': speedup,
        'is_consistent': is_consistent
    }


if __name__ == "__main__":
    os.chdir(UNIT3_PATH)
    sys.path.insert(0, UNIT3_PATH)
    results = run_benchmark()