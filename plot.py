import math
from collections import defaultdict

import matplotlib.pyplot as plt
import networkx as nx

from galois_viz.cayley import perm_label
from galois_viz.lattice import name_subgroup


_GEN_COLORS = [
    "#1f77b4",  # blue
    "#d62728",  # red
    "#2ca02c",  # green
    "#ff7f0e",  # orange
    "#9467bd",  # purple
    "#8c564b",  # brown
    "#e377c2",  # pink
    "#7f7f7f",  # grey
]


def draw_cayley(graph, group, out_path, title=None):
    """Render a Cayley MultiDiGraph and save as PNG."""
    fig, ax = plt.subplots(figsize=(8, 8))

    n = graph.number_of_nodes()
    if n <= 12:
        pos = nx.circular_layout(graph)
    else:
        pos = nx.spring_layout(graph, seed=42, k=1.5 / math.sqrt(n))

    nx.draw_networkx_nodes(
        graph, pos, ax=ax,
        node_color="#f5f5f5",
        edgecolors="#222",
        node_size=900,
        linewidths=1.2,
    )
    nx.draw_networkx_labels(graph, pos, ax=ax, font_size=8, font_family="monospace")

    edges_by_gen = defaultdict(list)
    for u, v, data in graph.edges(data=True):
        edges_by_gen[data["generator"]].append((u, v))

    for gen_idx, edges in edges_by_gen.items():
        color = _GEN_COLORS[gen_idx % len(_GEN_COLORS)]
        nx.draw_networkx_edges(
            graph, pos, ax=ax,
            edgelist=edges,
            edge_color=color,
            arrows=True,
            arrowsize=14,
            connectionstyle="arc3,rad=0.12",
            width=1.4,
            alpha=0.85,
        )

    legend_handles = []
    for i, gen in enumerate(group.generators):
        color = _GEN_COLORS[i % len(_GEN_COLORS)]
        legend_handles.append(
            plt.Line2D([0], [0], color=color, lw=2, label=f"g{i} = {perm_label(gen)}")
        )
    if legend_handles:
        ax.legend(handles=legend_handles, loc="lower left", framealpha=0.9, fontsize=9)

    if title:
        ax.set_title(title, fontsize=12)
    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def draw_lattice(subgroups, edges, group, out_path, title=None):
    """Draw the subgroup lattice as a Hasse diagram, annotated with the
    Galois correspondence (subfield degree over Q)."""
    parent_order = group.order()

    levels = defaultdict(list)
    for i, H in enumerate(subgroups):
        levels[H.order()].append(i)
    sorted_orders = sorted(levels.keys())

    x_spacing = 2.2
    y_spacing = 1.6
    pos = {}
    max_width = 0
    for y_idx, order in enumerate(sorted_orders):
        idxs = levels[order]
        m = len(idxs)
        max_width = max(max_width, m)
        for k, idx in enumerate(idxs):
            x = (k - (m - 1) / 2.0) * x_spacing
            pos[idx] = (x, y_idx * y_spacing)

    fig_w = max(7.0, 1.4 + x_spacing * max_width)
    fig_h = 2.0 + y_spacing * max(1, len(sorted_orders) - 1)
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))

    for u, v in edges:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        ax.plot([x1, x2], [y1, y2], color="#888", lw=1.0, zorder=1)

    for i, H in enumerate(subgroups):
        x, y = pos[i]
        order = H.order()
        field_degree = parent_order // order
        label = name_subgroup(H, parent_order)
        sub_text = f"{label}\norder {order}\n[K:Q]={field_degree}"
        ax.scatter([x], [y], s=2600, c="#fff", edgecolors="#222", linewidths=1.2, zorder=2)
        ax.text(x, y, sub_text, ha="center", va="center", fontsize=8, zorder=3)

    half_w = (max_width / 2.0) * x_spacing + 1.0
    ax.set_xlim(-half_w, half_w)
    ax.set_ylim(-0.9, (len(sorted_orders) - 1) * y_spacing + 0.9)

    if title:
        ax.set_title(title, fontsize=11, pad=14)

    ax.text(
        0.5, 1.005,
        "subgroup order ↑   ·   fixed-field degree [K:Q] ↓   (Galois correspondence)",
        transform=ax.transAxes, ha="center", va="bottom",
        fontsize=9, color="#555",
    )

    ax.set_axis_off()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
