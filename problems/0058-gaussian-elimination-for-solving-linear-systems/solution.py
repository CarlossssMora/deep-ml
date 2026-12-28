import numpy as np

def gaussian_elimination(A, b):
    """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix
    :param b: Right-hand side vector
    :return: Solution vector x
    """
    # M = [A | b]
    M = np.column_stack((A, b))
    m, n = A.shape
    solution = np.zeros(n)

    # Upper triangular matrix
    for row in range(m):
        column = row
        pivot = row + np.argmax(np.abs(M[row:, column]))
        M[[row, pivot]] = M[[pivot, row]]

        for i in range(row + 1, m):
            factor = M[i, column] / M[row, column]
            M[i] -= factor * M[row]

    # Backward substitution
    for row in range(m - 1, -1, -1):
        accum = 0
        
        for j in range(row + 1, n):
            accum += M[row, j] * solution[j]
        
        M[row, -1] -= accum
        M[row] /= M[row, row]
        solution[row] = M[row, -1]

    return solution
