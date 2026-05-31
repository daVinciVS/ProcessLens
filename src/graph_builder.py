"""Build and visualize the process flow graph from an event log."""
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import numpy as np
from pathlib import Path


def build_process_graph(df: pd.DataFrame) -> tuple[nx.DiGraph, dict]:
    G = nx.DiGraph()
    edge_counts: dict[tuple, int] = {}

    for _, group in df.groupby("case_id"):
        activities = group.sort_values("timestamp")["activity"].tolist()
        for src, dst in zip(activities[:-1], activities[1:]):
            edge_counts[(src, dst)] = edge_counts.get((src, dst), 0) + 1

    for (src, dst), count in edge_counts.items():
        G.add_edge(src, dst, weight=count)

    return G, edge_counts


def plot_process_graph(
    G: nx.DiGraph,
    edge_counts: dict,
    save_path: Path | None = None,
) -> None:
    fig, ax = plt.subplots(figsize=(14, 8))
    pos = nx.spring_layout(G, seed=42, k=2.5)

    in_degrees = dict(G.in_degree())
    node_colors = [in_degrees.get(n, 0) for n in G.nodes()]
    max_deg = max(node_colors) if node_colors else 1
    node_colors_norm = [c / max_deg for c in node_colors]

    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_color=node_colors_norm,
        cmap=cm.YlOrRd,
        node_size=2200,
        alpha=0.9,
    )
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=8, font_weight="bold")

    max_count = max(edge_counts.values()) if edge_counts else 1
    edge_widths = [2 + 4 * (edge_counts.get((u, v), 0) / max_count) for u, v in G.edges()]
    nx.draw_networkx_edges(
        G, pos, ax=ax,
        width=edge_widths,
        edge_color="#01696f",
        arrows=True,
        arrowsize=20,
        connectionstyle="arc3,rad=0.1",
    )

    edge_labels = {(u, v): d["weight"] for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7, ax=ax)

    ax.set_title("Process Flow Graph — Activity Transitions", fontsize=14, pad=20)
    ax.axis("off")
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved → {save_path}")
    plt.show()