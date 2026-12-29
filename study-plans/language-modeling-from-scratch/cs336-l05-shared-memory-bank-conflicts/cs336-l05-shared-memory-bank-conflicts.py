import numpy as np

def bank_conflict_analysis(byte_addresses: np.ndarray, num_banks: int = 32, bank_width_bytes: int = 4) -> dict:
    """
    Returns a dict of int64 arrays: bank_ids and conflict_degree.
    """
    bank_ids = byte_addresses // bank_width_bytes % num_banks
    mapping = {}
    for i, id in enumerate(bank_ids):
        if id in mapping:
            mapping[id].add(byte_addresses[i])
        else:
            mapping[id] = set([byte_addresses[i]])

    conflict_degree = [len(mapping[id]) for id in bank_ids]
    return {
        "bank_ids": np.asarray(bank_ids, dtype='int64'),
        "conflict_degree": np.asarray(conflict_degree, dtype='int64')
    }