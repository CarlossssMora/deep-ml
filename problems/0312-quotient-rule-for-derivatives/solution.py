import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    def evaluate(function):
        length = len(function) - 1
        return sum(coeff * (x ** (length - i)) for i, coeff in enumerate(function))

    def derivative(function):
        length = len(function)
        dev_func = np.zeros(length - 1)

        for i in range(length - 1):
            if i >= 0:
                dev_func[i] = function[i] * (length - 1 - i)
        
        return dev_func

    dev_g = derivative(g_coeffs)
    dev_h = derivative(h_coeffs)

    g_x = evaluate(g_coeffs)
    h_x = evaluate(h_coeffs)
    dev_g_x = evaluate(dev_g)
    dev_h_x = evaluate(dev_h)

    return (dev_g_x * h_x - g_x * dev_h_x) / (h_x ** 2)
