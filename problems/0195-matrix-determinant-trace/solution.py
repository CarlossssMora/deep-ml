def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """
    # Your code here
    def determinant(matrix):
        n = len(matrix)
        if n == 1:
            return matrix[0][0]

        if n == 2:
            return (matrix[0][0] * matrix[1][1]) - (matrix[0][1] * matrix[1][0])

        det = 0
        for column in range(n):
            minor = [row[:column] + row[column+1:] for row in matrix[1:]]
            det += (-1) ** column * matrix[0][column] * determinant(minor)

        return det 

    # Trace
    trace = sum(matrix[i][i] for i in range(len(matrix)))

    return (determinant(matrix), trace)
            