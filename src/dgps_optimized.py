"""
Optimized Data Generating Processes
- Vectorized operations for batch simulation generation
- Efficient memory usage with NumPy arrays
"""
import numpy as np
from scipy.special import expit

def generate_data_batch(n: int, nsim: int, scenario: str = "both_correct", 
                        seed: int = None) -> dict:
    """
    Generate data for multiple simulations at once using vectorized operations.
    
    Note: This matches the baseline DGP behavior exactly, including the
    PS_misspecified scenario where A is regenerated but Y uses original A.
    
    Args:
        n: Sample size per simulation
        nsim: Number of simulations to generate
        scenario: One of "both_correct", "OR_misspecified", "PS_misspecified"
        seed: Random seed for reproducibility
        
    Returns:
        dict with 'X', 'A', 'Y' arrays of shape (nsim, n)
    """
    if seed is not None:
        np.random.seed(seed)
    
    # Generate all covariates at once: shape (nsim, n)
    X = np.random.normal(0, 1, (nsim, n))
    
    # First generate A with correct propensity score (matches baseline)
    ps_correct = expit(0.4 + 0.6 * X)
    A = (np.random.random((nsim, n)) < ps_correct).astype(np.float64)
    
    # Generate Y using first A (matches baseline behavior)
    noise1 = np.random.normal(0, 1, (nsim, n))
    Y = 1 + 2 * A + 0.5 * X + noise1
    
    # Now apply scenario-specific modifications
    if scenario == "OR_misspecified":
        # Regenerate Y with sign(X) instead of X
        noise2 = np.random.normal(0, 1, (nsim, n))
        Y = 1 + 2 * A + 0.5 * np.sign(X) + noise2
    elif scenario == "PS_misspecified":
        # Regenerate A with different propensity score
        # Note: Y was already computed with original A (this matches baseline bug)
        ps_wrong = expit(0.2 - 0.8 * X)
        A = (np.random.random((nsim, n)) < ps_wrong).astype(np.float64)
    
    return {'X': X, 'A': A, 'Y': Y}
