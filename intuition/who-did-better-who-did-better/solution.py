def standout(score, class_scores):
    n = len(class_scores)
    mean = sum(class_scores) / n
    std = pow(sum(pow(x - mean, 2) for x in class_scores) / n, 0.5)
    return (score - mean) / std
