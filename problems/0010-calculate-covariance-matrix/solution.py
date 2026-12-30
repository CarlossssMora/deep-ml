def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    m, n = len(vectors), len(vectors[0])
    means = [sum(vector) / n for vector in vectors]
    cov_matrix = []

    for i in range(m):
        row = []
        
        for j in range(m):
            total_sum = sum(
                (xi - means[i]) * (xj - means[j]) for xi, xj in zip(vectors[i], vectors[j])
            )
            row.append(total_sum / (n - 1))

        cov_matrix.append(row)

    return cov_matrix