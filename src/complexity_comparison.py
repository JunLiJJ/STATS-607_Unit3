"""
Performance Comparison Visualization
Creates plots comparing baseline vs optimized performance.
"""
import sys
import os
import time
import numpy as np
import matplotlib.pyplot as plt
import importlib.util

UNIT3_PATH = '/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3'
BASELINE_PATH = os.path.join(UNIT3_PATH, 'Unit 2 baseline')

def measure_baseline_complexity():
    """Measure baseline runtime vs sample size"""
    sys.path.insert(0, BASELINE_PATH)
    original_dir = os.getcwd()
    os.chdir(BASELINE_PATH)
    
    from src.simulation import run_sim
    
    sample_sizes = [100, 200, 500, 1000]
    nsim = 30
    times = []
    
    print("Measuring BASELINE complexity...")
    for n in sample_sizes:
        start = time.time()
        run_sim(nsim=nsim, n=n, scenario="both_correct")
        elapsed = time.time() - start
        times.append(elapsed)
        print(f"  n={n}: {elapsed:.3f}s")
    
    os.chdir(original_dir)
    return sample_sizes, times


def measure_optimized_complexity():
    """Measure optimized runtime vs sample size"""
    # Load optimized modules
    spec = importlib.util.spec_from_file_location("dgps_optimized",
        os.path.join(UNIT3_PATH, "src/dgps_optimized.py"))
    dgps_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dgps_mod)
    
    spec = importlib.util.spec_from_file_location("methods_optimized",
        os.path.join(UNIT3_PATH, "src/methods_optimized.py"))
    methods_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(methods_mod)
    
    sample_sizes = [100, 200, 500, 1000]
    nsim = 30
    times = []
    
    print("\nMeasuring OPTIMIZED complexity...")
    for n in sample_sizes:
        start = time.time()
        data = dgps_mod.generate_data_batch(n=n, nsim=nsim, scenario="both_correct", seed=42)
        methods_mod.run_estimators_batch(data['X'], data['A'], data['Y'])
        elapsed = time.time() - start
        times.append(elapsed)
        print(f"  n={n}: {elapsed:.3f}s")
    
    return sample_sizes, times


def create_comparison_plots(baseline_sizes, baseline_times, opt_sizes, opt_times):
    """Create comparison visualizations"""
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # =========================================
    # Plot 1: Complexity comparison (log-log)
    # =========================================
    ax1 = axes[0]
    
    ax1.loglog(baseline_sizes, baseline_times, 'ro-', markersize=8, linewidth=2, label='Baseline')
    ax1.loglog(opt_sizes, opt_times, 'go-', markersize=8, linewidth=2, label='Optimized')
    
    # Fit lines
    baseline_slope = np.polyfit(np.log(baseline_sizes), np.log(baseline_times), 1)[0]
    opt_slope = np.polyfit(np.log(opt_sizes), np.log(opt_times), 1)[0]
    
    ax1.set_xlabel('Sample Size (n)', fontsize=12)
    ax1.set_ylabel('Runtime (seconds)', fontsize=12)
    ax1.set_title(f'Computational Complexity (Log-Log)\nBaseline: O(n^{baseline_slope:.2f}), Optimized: O(n^{opt_slope:.2f})', fontsize=12)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # =========================================
    # Plot 2: Timing comparison bar chart
    # =========================================
    ax2 = axes[1]
    
    x = np.arange(len(baseline_sizes))
    width = 0.35
    
    bars1 = ax2.bar(x - width/2, baseline_times, width, label='Baseline', color='#e74c3c')
    bars2 = ax2.bar(x + width/2, opt_times, width, label='Optimized', color='#27ae60')
    
    ax2.set_xlabel('Sample Size (n)', fontsize=12)
    ax2.set_ylabel('Runtime (seconds)', fontsize=12)
    ax2.set_title('Runtime Comparison by Sample Size', fontsize=12)
    ax2.set_xticks(x)
    ax2.set_xticklabels(baseline_sizes)
    ax2.legend()
    ax2.grid(True, alpha=0.3, axis='y')
    
    # =========================================
    # Plot 3: Speedup analysis
    # =========================================
    ax3 = axes[2]
    
    speedups = [b/o for b, o in zip(baseline_times, opt_times)]
    
    bars = ax3.bar(range(len(baseline_sizes)), speedups, color='#3498db', edgecolor='black')
    ax3.axhline(y=1, color='gray', linestyle='--', alpha=0.7)
    
    # Add value labels
    for bar, s in zip(bars, speedups):
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f'{s:.1f}x', ha='center', fontsize=11, fontweight='bold')
    
    ax3.set_xlabel('Sample Size (n)', fontsize=12)
    ax3.set_ylabel('Speedup Factor', fontsize=12)
    ax3.set_title('Speedup by Sample Size', fontsize=12)
    ax3.set_xticks(range(len(baseline_sizes)))
    ax3.set_xticklabels(baseline_sizes)
    ax3.set_ylim(0, max(speedups) * 1.2)
    ax3.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig(os.path.join(UNIT3_PATH, 'results/figures/complexity_comparison.png'),
                dpi=150, bbox_inches='tight')
    plt.close()
    
    print(f"\nPlot saved to results/figures/complexity_comparison.png")


def main():
    print("=" * 60)
    print("PERFORMANCE COMPARISON VISUALIZATION")
    print("=" * 60)
    
    # Measure both
    baseline_sizes, baseline_times = measure_baseline_complexity()
    opt_sizes, opt_times = measure_optimized_complexity()
    
    # Create plots
    create_comparison_plots(baseline_sizes, baseline_times, opt_sizes, opt_times)
    
    # Print summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    for n, bt, ot in zip(baseline_sizes, baseline_times, opt_times):
        speedup = bt / ot
        print(f"n={n}: Baseline={bt:.3f}s, Optimized={ot:.3f}s, Speedup={speedup:.1f}x")


if __name__ == "__main__":
    main()
