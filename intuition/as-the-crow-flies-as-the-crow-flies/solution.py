def distance(a, b):
    return pow(sum(pow(v2 - v1, 2) for v1, v2 in zip(a, b)), 0.5)
