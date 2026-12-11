import numpy as np

def complete(a, b, c, vectors):
    # "a is to b as c is to ?", e.g. complete("man", "king", "woman", vectors)
    # a, b, c: words: a is to b as c is to ?
    # vectors: {"man": [1.0, 1.0], "king": [4.0, 1.0], ...}
    # return a word: the closest word to c
    v_c = np.array(vectors[c])
    v1 = np.array(vectors[b]) - np.array(vectors[a]) + v_c
    closest = -1
    final_word = ""

    for word in vectors.keys():
        if c != word:
            v2 = np.array(vectors[word])
            cos_sim = v1 @ v2 / (np.linalg.norm(v1) * np.linalg.norm(v2))
            if cos_sim > closest:
                closest = cos_sim
                final_word = word
    
    return final_word
