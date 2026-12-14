import numpy as np

def product_rule_derivative(f_coeffs: list, g_coeffs: list) -> list:
    """
    Compute the derivative of the product of two polynomials.
    
    Args:
        f_coeffs: Coefficients of polynomial f, where f_coeffs[i] is the coefficient of x^i
        g_coeffs: Coefficients of polynomial g, where g_coeffs[i] is the coefficient of x^i
    
    Returns:
        Coefficients of (f*g)' as a list of floats rounded to 4 decimal places
    """
    # Your code here
    length_f = len(f_coeffs)
    length_g = len(g_coeffs)
    # Polynom with possible max pow
    f_g = np.zeros(length_f + length_g - 1) 
    
    # Computing f*g
    for i in range(length_f):
        for j in range(length_g):
            f_g[i+j] += f_coeffs[i] * g_coeffs[j]

    # Derivating f*g
    for i in range(1, len(f_g) + 1):
        if i < len(f_g):
            f_g[i-1] = f_g[i] *i
        else:
            f_g[i-1] = 0
    
    f_g = np.trim_zeros(f_g, trim='b')

    return np.zeros(1) if len (f_g) == 0 else f_g

