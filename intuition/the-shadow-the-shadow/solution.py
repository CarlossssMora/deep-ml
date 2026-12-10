def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    norm = pow(sum(c ** 2 for c in direction), 0.5)
    return sum(c1 * c2 / norm for c1, c2 in zip(arrow, direction))
