import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    dictionary = {
        'magnitude': np.linalg.norm(gradient, ord=2)
    }
    if np.array_equal(gradient, np.zeros(len(gradient))):
        dictionary['direction'] = np.zeros(len(gradient))
        dictionary['descent_direction'] = np.zeros(len(gradient))
    else:
        dictionary['direction'] = gradient / dictionary['magnitude']
        dictionary['descent_direction'] = -1 * dictionary['direction']

    return dictionary