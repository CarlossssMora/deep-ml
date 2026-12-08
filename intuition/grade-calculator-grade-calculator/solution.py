def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    final_score = 0
    denominator = 0
    for score, weight in zip(scores, weights):
        final_score += score * weight
        denominator += weight
    
    return final_score / denominator
