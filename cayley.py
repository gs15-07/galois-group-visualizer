import networkx as nx


def perm_label(p):
    """Compact cycle-notation label for a Permutation."""
    if p.is_Identity:
        return "e"
    cycles = p.cyclic_form
    if not cycles:
        return "e"
    return "".join("(" + " ".join(str(i) for i in c) + ")" for c in cycles)


def cayley_graph(group, generators=None):
    """Build the right Cayley graph of `group` with respect to `generators`.

    Nodes: group elements (labeled in cycle notation).
    Edges: e -> e * g, one per generator g, tagged with the generator index.

    Returns a networkx.MultiDiGraph.
    """
    if generators is None:
        generators = list(group.generators)
    if not generators:
        generators = [group.identity]

    elements = list(group.elements)
    label = {e: perm_label(e) for e in elements}

    G = nx.MultiDiGraph()
    for e in elements:
        G.add_node(label[e], element=e, order=e.order())

    for e in elements:
        for i, gen in enumerate(generators):
            target = e * gen
            G.add_edge(label[e], label[target], generator=i, gen_label=perm_label(gen))

    return G, label
