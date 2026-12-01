def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    def d(a: float, b: float, c: float) -> float:
        return a * b + c

    dist = d(a, b, c)

    def der(term) -> float:
        if term == 0:
            first_term = d(a + h, b, c)
        elif term == 1:
            first_term = d(a, b + h, c)
        else:
            first_term = d(a, b, c + h)

        return (first_term - dist) / h
    
    return (dist, der(0), der(1), der(2))
