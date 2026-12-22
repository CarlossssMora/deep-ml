def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []
    mode_for = 0

    if mode == 'row':
        n = len(matrix)
        m = len(matrix[0])
        mode_for = 1
    else:
        n = len(matrix[0])
        m = len(matrix)
        mode_for = 2
    
    for i in range(n):
        total_sum = 0
        for j in range(m):
            if mode_for == 1:
                total_sum += matrix[i][j]
            else:
                total_sum += matrix[j][i]
        
        means.append(total_sum / m)

    return means