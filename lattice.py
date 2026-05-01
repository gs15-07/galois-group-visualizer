from sympy.combinatorics import PermutationGroup


def _key(group):
    return frozenset(group.elements)


def all_subgroups(G):
    """Enumerate every subgroup of a finite PermutationGroup.

    Strategy: BFS over subgroups. Start from <e>; from each known subgroup H,
    extend by every element not in H and add the closure as a new subgroup.
    Bounded by the number of subgroups, so this terminates quickly for the
    small Galois groups produced by polynomials of degree <= 6.
    """
    identity = G.identity
    trivial = PermutationGroup([identity])
    seen = {_key(trivial): trivial}
    queue = [trivial]

    while queue:
        H = queue.pop()
        H_elts = H.elements
        for g in G.elements:
            if g in H_elts:
                continue
            gens = list(H.generators) + [g]
            K = PermutationGroup(gens)
            k = _key(K)
            if k not in seen:
                seen[k] = K
                queue.append(K)

    return list(seen.values())


def lattice_edges(subgroups):
    """Return covering relations of the subgroup lattice.

    Each edge (i, j) means subgroups[i] is covered by subgroups[j]
    (i.e. subgroups[i] is a strict subgroup of subgroups[j] with no
    intermediate subgroup). Indices match the input list.
    """
    elt_sets = [frozenset(H.elements) for H in subgroups]
    n = len(subgroups)

    strict_sub = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and elt_sets[i] < elt_sets[j]:
                strict_sub[i][j] = True

    edges = []
    for i in range(n):
        for j in range(n):
            if not strict_sub[i][j]:
                continue
            covered = True
            for k in range(n):
                if k == i or k == j:
                    continue
                if strict_sub[i][k] and strict_sub[k][j]:
                    covered = False
                    break
            if covered:
                edges.append((i, j))
    return edges


def name_subgroup(H, parent_order):
    """Best-effort short label for a subgroup."""
    n = H.order()
    if n == 1:
        return "{e}"
    if n == parent_order:
        return "G"
    if H.is_cyclic:
        return f"C_{n}"
    if H.is_abelian:
        return f"Ab_{n}"
    return f"H_{n}"
