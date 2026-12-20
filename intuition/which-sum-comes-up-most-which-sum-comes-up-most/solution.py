def chance_of_total(total, sides_a, sides_b):
    # total: the sum the two dice should add up to
    # sides_a, sides_b: how many faces each die has (6 for an ordinary die), numbered from 1
    # return the chance that one roll of the two dice adds up to total
    num_comb_fav = (min(total - 1, sides_a) - max(total - sides_b, 1)) + 1
    return max(0, num_comb_fav / (sides_a * sides_b))
