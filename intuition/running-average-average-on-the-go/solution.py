def update(average, count, new_value):
    values_sum = average * count
    values_sum += new_value
    count += 1
    return values_sum / count
