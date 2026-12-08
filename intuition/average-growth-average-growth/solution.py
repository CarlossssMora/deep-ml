def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    final_factor = 1
    for factor in factors:
        final_factor *= factor
    
    return pow(final_factor, 1 / len(factors))
