"""CLI entry point for the Galois group visualizer.

Examples:
    python main.py "x**3 - 2"
    python main.py "x**4 + 1" --out output/cyclotomic
    python main.py "x**5 - 2" --out output/x5_minus_2
"""
import argparse
import os
import sys

from galois_viz import (
    cayley_graph,
    compute_galois_group,
    all_subgroups,
    lattice_edges,
    draw_cayley,
    draw_lattice,
)


def run(poly_str, var, out_prefix):
    out_dir = os.path.dirname(out_prefix) or "."
    os.makedirs(out_dir, exist_ok=True)

    group, poly = compute_galois_group(poly_str, var=var)
    print(f"polynomial:    {poly.as_expr()}")
    print(f"galois group:  order {group.order()}, generators {group.generators}")

    cayley, _ = cayley_graph(group)
    cayley_path = f"{out_prefix}_cayley.png"
    draw_cayley(cayley, group, cayley_path,
                title=f"Cayley graph of Gal({poly.as_expr()} / Q)")
    print(f"wrote {cayley_path}")

    subs = all_subgroups(group)
    edges = lattice_edges(subs)
    lattice_path = f"{out_prefix}_lattice.png"
    draw_lattice(subs, edges, group, lattice_path,
                 title=f"Subgroup lattice of Gal({poly.as_expr()} / Q)")
    print(f"wrote {lattice_path}  ({len(subs)} subgroups, {len(edges)} covers)")


def main():
    parser = argparse.ArgumentParser(description="Galois group visualizer.")
    parser.add_argument("polynomial",
                        help="irreducible polynomial in `var`, e.g. 'x**3 - 2'")
    parser.add_argument("--var", default="x")
    parser.add_argument("--out", default="output/galois")
    args = parser.parse_args()

    try:
        run(args.polynomial, args.var, args.out)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
