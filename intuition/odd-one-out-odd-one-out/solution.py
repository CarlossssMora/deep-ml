import numpy as np

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    median = np.median(readings)
    gap = np.median(np.abs(readings - median))
    return (value - median) / gap
