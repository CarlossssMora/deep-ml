def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    times_both_green = sum(1 if (l1 + l2 == 2) else 0 for l1, l2 in log)
    return times_both_green / len(log)
