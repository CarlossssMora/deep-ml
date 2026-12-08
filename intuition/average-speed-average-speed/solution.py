def average_speed(speeds):
    max_speed = max(speeds)
    weights = [max_speed / speed for speed in speeds]
    return sum(speed * weight for speed, weight in zip(speeds, weights)) / sum(weights)