import numpy as np

def temperature_data_mixture(token_counts: list, alpha: int | float, training_budget: int) -> dict:
    """
    Returns a dict: probabilities, expected_tokens, expected_epochs (float64 arrays).
    """
    token_counts = np.asarray(token_counts, dtype = np.float64)

    mask = token_counts > 0
    probabilities = np.zeros_like(token_counts)

    if np.any(mask):
        log_counts = np.log(token_counts[mask])
        scaled = log_counts - np.max(log_counts)

        if alpha > 0 and alpha * np.min(scaled) == -np.inf:
            weights = (scaled == 0).astype(np.float64)
        else:
            weights = np.exp(alpha * scaled)

        probabilities[mask] = weights / np.sum(weights)

    expected_tokens = training_budget * probabilities

    expected_epochs = np.divide(
        expected_tokens,
        token_counts,
        out = np.zeros_like(token_counts),
        where = mask
    )

    return {
        "probabilities": probabilities,
        "expected_tokens": expected_tokens,
        "expected_epochs": expected_epochs
    }