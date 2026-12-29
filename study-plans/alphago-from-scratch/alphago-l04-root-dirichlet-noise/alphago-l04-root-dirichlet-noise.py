import numpy as np

def mix_root_dirichlet_noise(
    priors: np.ndarray,
    noise: np.ndarray,
    legal_mask: np.ndarray,
    epsilon: float,
) -> np.ndarray:
    """
    Returns the mixed float64 prior array in the original action order.
    """
    p = priors[legal_mask].astype(np.float64)
    n = noise[legal_mask].astype(np.float64)

    p /= p.max()
    n /= n.max()

    p /= p.sum()
    n /= n.sum()

    result = np.zeros(priors.shape, dtype=np.float64)
    result[legal_mask] = (1.0 - epsilon) * p + epsilon * n

    return result
