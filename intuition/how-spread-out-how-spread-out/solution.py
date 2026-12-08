def spread(values):
    n = len(values)
    mean = sum(values) / n
    return pow(sum(pow(x - mean, 2) for x in values) / n, 0.5)
