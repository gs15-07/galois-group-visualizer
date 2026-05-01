"""Run the visualizer on a curated set of polynomials.

Each entry shows a different Galois group structure:
    x**2 - 2     -> C_2  (cyclic, order 2)
    x**3 - 2     -> S_3  (smallest non-abelian, order 6)
    x**4 + 1     -> V_4  (Klein four, order 4)
    x**4 - 2     -> D_4  (dihedral, order 8)
    x**5 - 2     -> F_20 (Frobenius, order 20)

Run from the project root:

    python examples/demo.py
"""
import os
import sys

# Make the package importable when run from the project root.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import run


CASES = [
    ("x**2 - 2", "C_2"),
    ("x**3 - 2", "S_3"),
    ("x**4 + 1", "V_4_klein_four"),
    ("x**4 - 2", "D_4"),
    ("x**5 - 2", "F_20_frobenius"),
]


def main():
    out_dir = "output/demo"
    os.makedirs(out_dir, exist_ok=True)
    for poly, slug in CASES:
        print(f"\n=== {poly}  ->  {slug} ===")
        run(poly, "x", os.path.join(out_dir, slug))


if __name__ == "__main__":
    main()
