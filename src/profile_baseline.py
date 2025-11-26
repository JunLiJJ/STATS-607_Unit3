"""
Runtime Profiling for Baseline Simulation
Identifies where time is spent in the Unit 2 simulation code.
"""
import sys
import os
import cProfile
import pstats
import io
import time

# Add Unit 2 baseline to path
sys.path.insert(0, '/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3/Unit 2 baseline')
os.chdir('/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3/Unit 2 baseline')

from src.simulation import run_sim

def profile_simulation():
    """Profile the baseline simulation and return results"""
    print("=" * 60)
    print("RUNTIME PROFILING - BASELINE SIMULATION")
    print("=" * 60)
    
    # Profile the simulation
    profiler = cProfile.Profile()
    
    print("\nRunning profiled simulation (3 scenarios × 500 simulations)...")
    start_time = time.time()
    
    profiler.enable()
    results = []
    for scenario in ["both_correct", "OR_misspecified", "PS_misspecified"]:
        result = run_sim(nsim=500, n=500, scenario=scenario)
        results.append(result)
    profiler.disable()
    
    total_time = time.time() - start_time
    
    print(f"\nTotal runtime: {total_time:.2f} seconds")
    print(f"Total simulations: 1500")
    print(f"Time per simulation: {total_time/1500:.4f} seconds")
    
    # Analyze profile results
    print("\n" + "=" * 60)
    print("TOP 15 TIME-CONSUMING FUNCTIONS (by cumulative time)")
    print("=" * 60)
    
    # Capture stats output
    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream)
    stats.sort_stats('cumulative')
    stats.print_stats(15)
    print(stream.getvalue())
    
    # Also show by total time
    print("\n" + "=" * 60)
    print("TOP 10 FUNCTIONS (by internal time)")
    print("=" * 60)
    
    stream2 = io.StringIO()
    stats2 = pstats.Stats(profiler, stream=stream2)
    stats2.sort_stats('tottime')
    stats2.print_stats(10)
    print(stream2.getvalue())
    
    return total_time, profiler

if __name__ == "__main__":
    total_time, profiler = profile_simulation()
