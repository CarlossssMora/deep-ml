import numpy as np

def matrix_rank(A: np.ndarray, tol: float = 1e-10) -> int:
    """
    Compute the rank of a matrix.
    
    Args:
        A: Input matrix of shape (m, n)
        tol: Tolerance for considering values as zero
    
    Returns:
        The rank of the matrix (integer)
    """
    # Your code here
    m, n = A.shape
    M = A.astype(np.float64)
    row_rank = 0

    for column in range(n):
        if row_rank >= m:
            break
        
        pivot = row_rank + np.argmax(np.abs(M[row_rank:, column]))
        
        # Case: We couldn't find a pivot
        if M[pivot, column] == 0 or abs(M[pivot, column]) < tol:
            continue
        
        M[[row_rank, pivot]] = M[[pivot, row_rank]]

        for i in range(row_rank + 1, m):
            factor = M[i, column] / M[row_rank, column]
            M[i] -= factor * M[row_rank]
        
        row_rank += 1
    
    return row_rank