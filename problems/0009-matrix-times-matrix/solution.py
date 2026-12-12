def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    cols_a = len(a[0])
    rows_b = len(b)

    if cols_a != rows_b:
        return -1

    rows_a = len(a)
    cols_b = len(b[0])
    c = []

    for i in range(rows_a):
        row = []
        
        for j in range(cols_b):
            total_sum = 0
            
            for l in range(cols_a):
                total_sum += a[i][l] * b[l][j]
            
            row.append(total_sum)
        
        c.append(row)
    
    return c