def find_treasure(start_x: float) -> float:
    """
    Find the x-coordinate where f(x) = x^4 - 3x^3 + 2 is minimized.

  Returns:
        float: The x-coordinate of the minimum point.
    """
    # Your code here
    final_x = start_x
    lowest_y = float('inf')
    slope = 10


    while True:
      x = final_x
      for x_i in (x - 0.1, x, x + 0.1):
        y = (x_i ** 4) - (3 * x_i ** 3) + 2
        if y < lowest_y:
          lowest_y = y
          final_x = x_i

      slope = 4 * (final_x ** 3) - 9 * (final_x ** 2)
      second_deriv = 12 * (final_x ** 2) - 18 * final_x
      final_x -= 0.06 * slope
      if -0.01 <= slope and slope <= 0.01 and second_deriv > 0:
        break
    
    return final_x