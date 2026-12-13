import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    """
    Compute the specified norm of the input array.

    'l1', 'l2' and 'linf' are entrywise norms and accept a 1D or 2D array.
    'frobenius' is a matrix norm and must raise a ValueError if arr is not 2D.

    Args:
        arr: Input numpy array (1D or 2D)
        norm_type: Type of norm ('l1', 'l2', 'linf', or 'frobenius')

    Returns:
        The computed norm as a float
    """
    np_norms = {
        'l1': 1,
        'l2': 2,
        'linf': np.inf,
        'frobenius': 'fro'
    }
    # Your code here
    if norm_type not in np_norms:
        raise ValueError(f"{norm_type} is not a valid norm type.")

    if norm_type == 'frobenius' and len(arr.shape) != 2:
        raise ValueError("This array is not valid for Frobenius Norm.")

    if len(arr.shape) == 2 and norm_type != 'frobenius':
        return float(np.linalg.norm(arr.reshape(-1), ord=np_norms[norm_type]))
    
    return float(np.linalg.norm(arr, ord=np_norms[norm_type]))
    

