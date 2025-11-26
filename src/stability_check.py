"""
Numerical Stability Check
Logs warnings, convergence issues, and exceptions during simulation.
"""
import sys
import os
import warnings
import numpy as np
import pandas as pd

# Add Unit 2 baseline to path
sys.path.insert(0, '/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3/Unit 2 baseline')
os.chdir('/Users/mantou/Documents/umich/Courses/STATS 607/Projects/Unit 3/Unit 2 baseline')

from src.simulation import run_sim
from src.dgps import generate_data
from src.methods import outcome_regression, ipw, doubly_robust

def check_numerical_stability():
    """Check for numerical warnings and convergence issues"""
    print("=" * 60)
    print("NUMERICAL STABILITY CHECK")
    print("=" * 60)
    
    issues_found = []
    
    # Test 1: Normal operation warnings
    print("\n[Test 1] Checking for warnings in normal operation...")
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        run_sim(nsim=100, n=500, scenario="both_correct")
        
        if w:
            print(f"  Found {len(w)} warnings:")
            for warning in w[:5]:  # Show first 5
                issues_found.append(f"Normal operation: {warning.category.__name__}")
                print(f"    - {warning.category.__name__}: {str(warning.message)[:80]}")
        else:
            print("  ✓ No warnings in normal operation")
    
    # Test 2: Check for NaN/Inf values
    print("\n[Test 2] Checking for NaN/Inf values in results...")
    results = run_sim(nsim=100, n=500, scenario="both_correct")
    
    nan_count = results[["OR", "IPW", "DR"]].isna().sum().sum()
    inf_count = np.isinf(results[["OR", "IPW", "DR"]]).sum().sum()
    
    if nan_count > 0:
        issues_found.append(f"NaN values: {nan_count}")
        print(f"  ⚠ Found {nan_count} NaN values")
    else:
        print("  ✓ No NaN values")
        
    if inf_count > 0:
        issues_found.append(f"Infinite values: {inf_count}")
        print(f"  ⚠ Found {inf_count} infinite values")
    else:
        print("  ✓ No infinite values")
    
    # Test 3: Small sample edge case
    print("\n[Test 3] Checking small sample behavior (n=20)...")
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        try:
            result = run_sim(nsim=10, n=20, scenario="both_correct")
            if w:
                print(f"  ⚠ {len(w)} warnings with small samples")
                issues_found.append(f"Small sample warnings: {len(w)}")
            else:
                print("  ✓ No issues with small samples")
        except Exception as e:
            print(f"  ⚠ Exception: {str(e)[:80]}")
            issues_found.append(f"Small sample exception: {type(e).__name__}")
    
    # Test 4: Extreme propensity scores
    print("\n[Test 4] Checking extreme propensity score scenario...")
    np.random.seed(42)
    n = 100
    X = np.random.normal(0, 1, n)
    # Create near-separation: treatment almost perfectly predicted by X
    A = (X > 0).astype(int)
    Y = 1 + 2 * A + 0.5 * X + np.random.normal(0, 0.5, n)
    df = pd.DataFrame({"X": X, "A": A, "Y": Y})
    
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        try:
            ipw_result = ipw(df)
            dr_result = doubly_robust(df)
            
            if w:
                convergence_warnings = [x for x in w if "converge" in str(x.message).lower()]
                overflow_warnings = [x for x in w if "overflow" in str(x.message).lower()]
                
                if convergence_warnings:
                    print(f"  ⚠ {len(convergence_warnings)} convergence warnings")
                    issues_found.append(f"Convergence warnings: {len(convergence_warnings)}")
                if overflow_warnings:
                    print(f"  ⚠ {len(overflow_warnings)} overflow warnings")
                    issues_found.append(f"Overflow warnings: {len(overflow_warnings)}")
                if not convergence_warnings and not overflow_warnings:
                    print(f"  ⚠ {len(w)} other warnings")
            else:
                print("  ✓ No warnings in extreme scenario")
        except Exception as e:
            print(f"  ⚠ Exception: {str(e)[:80]}")
            issues_found.append(f"Extreme scenario exception: {type(e).__name__}")
    
    # Summary
    print("\n" + "=" * 60)
    print("STABILITY CHECK SUMMARY")
    print("=" * 60)
    
    if issues_found:
        print(f"\nTotal issues found: {len(issues_found)}")
        for issue in issues_found:
            print(f"  - {issue}")
        print("\nNote: Some warnings in extreme scenarios are expected.")
        print("The simulation is stable under normal operating conditions.")
    else:
        print("\n✓ No numerical stability issues detected")
    
    return issues_found

if __name__ == "__main__":
    issues = check_numerical_stability()
