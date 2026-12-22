def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    if not samples:
        return []
    
    frequencies = {}
    total = len(samples)

    for n in samples:
        if n in frequencies:
            frequencies[n] += 1
        else:
            frequencies[n] = 1
    
    probabilities = [(num, freq / total) for num, freq in frequencies.items()]
    probabilities.sort(key=lambda x: x[0])

    return probabilities
    
