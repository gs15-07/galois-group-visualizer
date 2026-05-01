# Galois Group Visualizer

Compute and visualize the Galois group of an irreducible polynomial over **Q**
as a Cayley graph and as a Hasse diagram of its subgroup lattice, with each
subgroup annotated by the degree of the corresponding fixed field via the
Galois correspondence.

Built on [SymPy](https://www.sympy.org/) (Galois group computation),
[NetworkX](https://networkx.org/) (graph data structures), and
[Matplotlib](https://matplotlib.org/) (rendering).

## Install

```bash
python -m pip install -r requirements.txt
```

Requires Python 3.10+.

## Usage

Single polynomial:

```bash
python main.py "x**3 - 2"
python main.py "x**4 + 1" --out output/cyclotomic
python main.py "x**5 - 2" --out output/x5_minus_2
```

Each run produces two PNGs at the given prefix:
- `<prefix>_cayley.png` — Cayley graph; nodes are group elements in cycle
  notation, edges are colored by generator.
- `<prefix>_lattice.png` — Hasse diagram of the subgroup lattice; every node
  shows the subgroup's order and the fixed-field degree `[K:Q]` it
  corresponds to under the Galois correspondence.

Run the curated demo set (C₂, S₃, V₄, D₄, F₂₀):

```bash
python examples/demo.py
```

## What gets computed

| Polynomial | Galois group | Order | Subgroups | Covers |
|---|---|---|---|---|
| `x^2 - 2`  | C₂              | 2  | 2  | 1  |
| `x^3 - 2`  | S₃              | 6  | 6  | 8  |
| `x^4 + 1`  | V₄ (Klein four) | 4  | 5  | 6  |
| `x^4 - 2`  | D₄              | 8  | 10 | 15 |
| `x^5 - 2`  | F₂₀ (Frobenius) | 20 | 14 | 23 |

## How it works

1. **Galois group.** `sympy.polys.numberfields.galoisgroups.galois_group`
   returns a `PermutationGroup` acting on the roots, for irreducible
   polynomials over **Q** up to degree 6.
2. **Cayley graph.** For each element `e` in the group and each generator
   `g`, draw a directed edge `e -> e * g` colored by generator index.
3. **Subgroup lattice.** BFS from the trivial subgroup `<e>`: from each
   known subgroup `H`, extend by every group element not in `H` and add
   the closure as a new subgroup. Bounded by the (finite) number of
   subgroups, so this terminates quickly for the small Galois groups
   produced by polynomials of degree ≤ 6.
4. **Cover relations.** A pair `H < K` is drawn as an edge iff there is
   no intermediate `L` with `H < L < K`.
5. **Galois correspondence.** Each subgroup `H` of the Galois group `G`
   fixes an intermediate field `L^H`, and `[L^H : Q] = |G|/|H|`. Every
   lattice node is labeled with this degree.

## Project layout

```
galoisgroupvisual/
├── main.py                # CLI entry
├── requirements.txt
├── galois_viz/
│   ├── __init__.py
│   ├── group.py           # compute_galois_group(poly) -> PermutationGroup
│   ├── cayley.py          # cayley_graph(group, generators)
│   ├── lattice.py         # all_subgroups(G), lattice_edges(subgroups)
│   └── plot.py            # draw_cayley(...), draw_lattice(...)
└── examples/
    └── demo.py            # batch run on canonical cases
```

## Limitations

- SymPy's `galois_group` is exact for irreducible polynomials over **Q**
  up to degree 6. Higher degrees may not be supported.
- Reducible inputs raise an error — factor first and run on each factor.
- The subgroup-lattice BFS becomes expensive for groups much larger than
  ~50 elements; intended for the small Galois groups arising at low
  degrees, not for arbitrary finite groups.
