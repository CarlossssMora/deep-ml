def together(xs, ys):
    # xs, ys: two lists of the same length, e.g. hours studied and test scores
    # return one number: how much they move together
    mean_x = sum(x for x in xs) / len(xs)
    mean_y = sum(y for y in ys) / len(ys)
    gaps_x = [x - mean_x for x in xs]
    gaps_y = [y - mean_y for y in ys]
    norm_gaps_x = pow(sum(gap_x ** 2 for gap_x in gaps_x) ,0.5)
    norm_gaps_y = pow(sum(gap_y ** 2 for gap_y in gaps_y), 0.5)
    return sum(gap_x * gap_y for gap_x, gap_y in zip(gaps_x, gaps_y)) / (norm_gaps_x * norm_gaps_y)
