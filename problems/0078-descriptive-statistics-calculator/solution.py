import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    dataa = data
    statistics = {}
    freq = {}

    if isinstance(data, list):
        dataa = np.array(data)
    
    for n in dataa:
        if n in freq:
            freq[n] += 1
        else:
            freq[n] = 1

    statistics['mean'] = np.mean(dataa)
    statistics['median'] = np.median(dataa)
    statistics['mode'] = max(dataa, key=freq.get)
    statistics['variance'] = np.var(dataa)
    statistics['standard_deviation'] = statistics['variance'] ** 0.5
    for p in [25, 50, 75]:
        statistics[f'{p}th_percentile'] = np.percentile(dataa, p)
    statistics['interquartile_range'] = statistics['75th_percentile'] - statistics['25th_percentile']

    return statistics