"""
Regression Tests for Optimized Simulation

Verifies that the optimized implementation produces equivalent results to baseline.
"""
import sys
import os
import numpy as np
import pandas as pd

# Setup paths
UNIT3_PATH = '/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3'
BASELINE_PATH = os.path.join(UNIT3_PATH, 'Unit 2 baseline')

sys.path.insert(0, UNIT3_PATH)
sys.path.insert(0, BASELINE_PATH)


def load_modules():
    """Load optimized modules"""
    import importlib.util
    
    spec = importlib.util.spec_from_file_location("dgps_optimized",
        os.path.join(UNIT3_PATH, "src/dgps_optimized.py"))
    dgps_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dgps_mod)
    
    spec = importlib.util.spec_from_file_location("methods_optimized",
        os.path.join(UNIT3_PATH, "src/methods_optimized.py"))
    methods_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(methods_mod)
    
    return dgps_mod, methods_mod


def test_data_generation():
    """Test that optimized DGP produces valid data"""
    print("Test 1: Data Generation")
    dgps_mod, _ = load_modules()
    
    for scenario in ["both_correct", "OR_misspecified", "PS_misspecified"]:
        data = dgps_mod.generate_data_batch(n=100, nsim=10, scenario=scenario, seed=42)
        
        # Check shapes
        assert data['X'].shape == (10, 100), f"Wrong X shape for {scenario}"
        assert data['A'].shape == (10, 100), f"Wrong A shape for {scenario}"
        assert data['Y'].shape == (10, 100), f"Wrong Y shape for {scenario}"
        
        # Check value ranges
        assert np.all((data['A'] == 0) | (data['A'] == 1)), f"A not binary for {scenario}"
        assert np.isfinite(data['Y']).all(), f"Y has non-finite values for {scenario}"
        
        print(f"  ✓ {scenario} scenario")
    
    return True


def test_estimators():
    """Test that optimized estimators produce valid results"""
    print("\nTest 2: Estimators")
    dgps_mod, methods_mod = load_modules()
    
    # Generate sample data
    data = dgps_mod.generate_data_batch(n=500, nsim=50, scenario="both_correct", seed=42)
    
    # Test OR
    or_estimates = methods_mod.outcome_regression_batch(data['X'], data['A'], data['Y'])
    assert len(or_estimates) == 50, "Wrong number of OR estimates"
    assert np.isfinite(or_estimates).all(), "OR has non-finite values"
    assert 1.5 < np.mean(or_estimates) < 2.5, f"OR mean {np.mean(or_estimates)} out of range"
    print("  ✓ Outcome Regression")
    
    # Test IPW
    ipw_estimates = methods_mod.ipw_batch(data['X'], data['A'], data['Y'])
    assert len(ipw_estimates) == 50, "Wrong number of IPW estimates"
    assert np.isfinite(ipw_estimates).all(), "IPW has non-finite values"
    assert 1.5 < np.mean(ipw_estimates) < 2.5, f"IPW mean {np.mean(ipw_estimates)} out of range"
    print("  ✓ IPW")
    
    # Test DR
    dr_estimates = methods_mod.doubly_robust_batch(data['X'], data['A'], data['Y'])
    assert len(dr_estimates) == 50, "Wrong number of DR estimates"
    assert np.isfinite(dr_estimates).all(), "DR has non-finite values"
    assert 1.5 < np.mean(dr_estimates) < 2.5, f"DR mean {np.mean(dr_estimates)} out of range"
    print("  ✓ Doubly Robust")
    
    return True


def test_baseline_comparison():
    """Test that optimized results match baseline within tolerance"""
    print("\nTest 3: Baseline Comparison")
    dgps_mod, methods_mod = load_modules()
    
    # Run baseline
    original_dir = os.getcwd()
    os.chdir(BASELINE_PATH)
    from src.simulation import run_sim
    
    baseline_results = run_sim(nsim=50, n=500, scenario="both_correct")
    baseline_means = baseline_results[["OR", "IPW", "DR"]].mean()
    os.chdir(original_dir)
    
    # Run optimized
    data = dgps_mod.generate_data_batch(n=500, nsim=50, scenario="both_correct", seed=42)
    estimates = methods_mod.run_estimators_batch(data['X'], data['A'], data['Y'])
    optimized_means = pd.Series({
        'OR': np.mean(estimates['OR']),
        'IPW': np.mean(estimates['IPW']),
        'DR': np.mean(estimates['DR'])
    })
    
    # Compare
    diff = (baseline_means - optimized_means).abs()
    max_diff = diff.max()
    
    print(f"  Baseline means: OR={baseline_means['OR']:.4f}, IPW={baseline_means['IPW']:.4f}, DR={baseline_means['DR']:.4f}")
    print(f"  Optimized means: OR={optimized_means['OR']:.4f}, IPW={optimized_means['IPW']:.4f}, DR={optimized_means['DR']:.4f}")
    print(f"  Maximum difference: {max_diff:.4f}")
    
    assert max_diff < 0.2, f"Maximum difference {max_diff} exceeds tolerance"
    print("  ✓ Results are consistent (max diff < 0.2)")
    
    return True


def test_edge_cases():
    """Test edge cases and numerical stability"""
    print("\nTest 4: Edge Cases")
    dgps_mod, methods_mod = load_modules()
    
    # Small sample
    data = dgps_mod.generate_data_batch(n=20, nsim=10, scenario="both_correct", seed=42)
    estimates = methods_mod.run_estimators_batch(data['X'], data['A'], data['Y'])
    assert np.isfinite(estimates['OR']).all(), "OR not finite for small sample"
    assert np.isfinite(estimates['IPW']).all(), "IPW not finite for small sample"
    assert np.isfinite(estimates['DR']).all(), "DR not finite for small sample"
    print("  ✓ Small sample (n=20)")
    
    # Large sample
    data = dgps_mod.generate_data_batch(n=5000, nsim=5, scenario="both_correct", seed=42)
    estimates = methods_mod.run_estimators_batch(data['X'], data['A'], data['Y'])
    assert np.isfinite(estimates['OR']).all(), "OR not finite for large sample"
    assert np.isfinite(estimates['IPW']).all(), "IPW not finite for large sample"
    assert np.isfinite(estimates['DR']).all(), "DR not finite for large sample"
    print("  ✓ Large sample (n=5000)")
    
    return True


def run_all_tests():
    """Run all regression tests"""
    print("=" * 60)
    print("REGRESSION TESTS")
    print("=" * 60)
    print()
    
    tests = [
        ("Data Generation", test_data_generation),
        ("Estimators", test_estimators),
        ("Baseline Comparison", test_baseline_comparison),
        ("Edge Cases", test_edge_cases),
    ]
    
    passed = 0
    failed = 0
    
    for name, test_func in tests:
        try:
            test_func()
            passed += 1
        except AssertionError as e:
            print(f"  ✗ FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"  ✗ ERROR: {e}")
            failed += 1
    
    print()
    print("=" * 60)
    print(f"RESULTS: {passed} passed, {failed} failed")
    print("=" * 60)
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)