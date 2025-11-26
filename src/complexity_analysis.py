"""
Computational Complexity Analysis
Measures how runtime scales with sample size n.
"""
import sys
import os
import time
import numpy as np
import matplotlib.pyplot as plt

# Add Unit 2 baseline to path
sys.path.insert(0, '/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3/Unit 2 baseline')
os.chdir('/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3/Unit 2 baseline')

from src.simulation import run_sim

def measure_complexity():
    """Measure runtime as a function of sample size n"""
    print("=" * 60)
    print("COMPUTATIONAL COMPLEXITY ANALYSIS")
    print("=" * 60)
    
    # Test different sample sizes
    sample_sizes = [100, 200, 500, 1000, 2000]
    nsim = 50  # Fewer simulations for timing
    times = []
    
    print(f"\nTiming {nsim} simulations for each sample size...")
    print("-" * 40)
    
    for n in sample_sizes:
        start = time.time()
        run_sim(nsim=nsim, n=n, scenario="both_correct")
        elapsed = time.time() - start
        times.append(elapsed)
        print(f"n = {n:4d}: {elapsed:.3f} seconds ({elapsed/nsim*1000:.2f} ms per sim)")
    
    # Fit log-log regression to estimate complexity
    log_n = np.log(sample_sizes)
    log_t = np.log(times)
    
    # Linear fit: log(t) = a + b*log(n) => t = C * n^b
    coeffs = np.polyfit(log_n, log_t, 1)
    slope = coeffs[0]
    
    print("\n" + "=" * 60)
    print("COMPLEXITY ANALYSIS RESULTS")
    print("=" * 60)
    print(f"\nEmpirical complexity exponent: {slope:.3f}")
    print(f"Estimated complexity: O(n^{slope:.2f})")
    
    if slope < 0.5:
        print("Interpretation: Sub-linear or constant time (overhead dominated)")
    elif slope < 1.5:
        print("Interpretation: Approximately linear O(n)")
    elif slope < 2.5:
        print("Interpretation: Approximately quadratic O(n²)")
    else:
        print("Interpretation: Higher than quadratic complexity")
    
    # Create visualization
    plt.figure(figsize=(10, 6))
    
    # Log-log plot
    plt.subplot(1, 2, 1)
    plt.loglog(sample_sizes, times, 'bo-', markersize=8, linewidth=2, label='Measured')
    
    # Fitted line
    fitted_times = np.exp(coeffs[1]) * np.array(sample_sizes) ** slope
    plt.loglog(sample_sizes, fitted_times, 'r--', linewidth=2, 
               label=f'Fitted: O(n^{slope:.2f})')
    
    plt.xlabel('Sample Size (n)', fontsize=12)
    plt.ylabel('Runtime (seconds)', fontsize=12)
    plt.title('Computational Complexity (Log-Log Scale)', fontsize=14)
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Linear plot
    plt.subplot(1, 2, 2)
    plt.plot(sample_sizes, times, 'bo-', markersize=8, linewidth=2)
    plt.xlabel('Sample Size (n)', fontsize=12)
    plt.ylabel('Runtime (seconds)', fontsize=12)
    plt.title('Runtime vs Sample Size (Linear Scale)', fontsize=14)
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3/results/figures/complexity_analysis.png', 
                dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"\nPlot saved to results/figures/complexity_analysis.png")
    
    return sample_sizes, times, slope

if __name__ == "__main__":
    sample_sizes, times, slope = measure_complexity()
