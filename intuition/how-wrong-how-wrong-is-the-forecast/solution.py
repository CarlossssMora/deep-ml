def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    return sum(abs(predic - real) ** 2 for predic, real in zip(forecast, actual)) / len(forecast)
