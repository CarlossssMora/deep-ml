def typos(a, b):
    # a: the word that was typed, e.g. "kiten"
    # b: a dictionary word to compare it with, e.g. "kitten"
    # return the fewest single-letter fixes (replace one letter, insert one, or delete one) that turn a into b
    solution = []
    len_a = len(a)
    len_b = len(b)
    for i in range(0, len_a + 1):
        solution.append([0 for _ in range(0, len_b + 1)])
    
    for i in range(0, len_a + 1):
        for j in range(0, len_b + 1):
            if i == 0 and j == 0:
                continue
            lowest = float('inf')
            prev_i = i - 1
            prev_j = j - 1
            # Insertion
            if prev_j >= 0:
                if solution[i][prev_j] + 1 < lowest:
                    lowest = solution[i][prev_j] + 1

            # Sustitution
            if prev_i >= 0 and prev_j >= 0:
                same = 1
                if a[prev_i] == b[prev_j]:
                    same = 0
                if solution[prev_i][prev_j] + same < lowest:
                    lowest = solution[prev_i][prev_j] + same
            
            # Elimination
            if prev_i >= 0:
                if solution[prev_i][j] + 1 < lowest:
                    lowest = solution[prev_i][j] + 1
            
            # Final cost
            solution[i][j] = lowest
    
    return solution[len_a][len_b]
