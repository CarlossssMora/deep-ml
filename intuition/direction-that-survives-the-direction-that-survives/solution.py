import numpy as np

def settle(rule, start):
    # rule: 2x2 (a numpy array); next year's pond is rule @ pond, a pond being [tadpoles, frogs]
    # start: this year's [tadpoles, frogs] (a numpy array)
    # return mix, growth: the [tadpole share, frog share] it settles on (adding to 1), and its growth per year
    eigenvalues, eigenvectors = np.linalg.eig(rule)
    ind_arg_max = np.argmax(np.abs(eigenvalues))
    growth = eigenvalues[ind_arg_max]
    mix = eigenvectors[:, ind_arg_max]
    return mix / sum(mix), growth
