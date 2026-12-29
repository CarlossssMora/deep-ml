
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    L_norm = sum(value ** 2 for value in L) ** 0.5
    unit_L = [value / L_norm for value in L]
    v_l = sum(v_i * l_i for v_i, l_i in zip(v, unit_L))
    return [v_l * l_i for l_i in unit_L]
