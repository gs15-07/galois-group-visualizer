from sympy import Poly, symbols, sympify
from sympy.polys.numberfields.galoisgroups import galois_group


def compute_galois_group(poly_input, var="x"):
    """Compute Galois group of an irreducible univariate polynomial over Q.

    poly_input: a sympy expression, a string like 'x**3 - 2', or a Poly.
    Returns (PermutationGroup, Poly).
    """
    x = symbols(var)
    if isinstance(poly_input, Poly):
        poly = poly_input
    elif isinstance(poly_input, str):
        poly = Poly(sympify(poly_input), x)
    else:
        poly = Poly(poly_input, x)

    if not poly.is_univariate:
        raise ValueError("Polynomial must be univariate.")
    if poly.degree() < 1:
        raise ValueError("Polynomial must have degree >= 1.")
    if not poly.is_irreducible:
        raise ValueError(
            f"Polynomial {poly.as_expr()} is reducible over Q. "
            f"galois_group requires an irreducible polynomial."
        )

    group, _is_alt = galois_group(poly, by_name=False)
    return group, poly
