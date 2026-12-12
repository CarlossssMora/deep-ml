def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    len_col_a = len(a[0])
    len_b = len(b)
    
    if len(a[0]) != len(b):
        return -1
    
    final_v = []
    for i in range(len(a)):
        total_sum = 0
        
        for j in range(len_b):
            total_sum += a[i][j] * b[j]
        
        final_v.append(total_sum)
    
    return final_v