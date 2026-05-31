"""Bottleneck detection: activities with highest wait time and frequency."""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


def detect_bottlenecks(df: pd.DataFrame, activity_stats: pd.DataFrame) -> pd.DataFrame:
    freq = df["activity"].value_counts().rename("frequency").reset_index()
    freq.columns = ["activity", "frequency"]

    result = activity_stats.merge(freq, on="activity", how="left")

    result["norm_mean"] = result["mean"]      / result["mean"].max()
    result["norm_freq"] = result["frequency"] / result["frequency"].max()
    result["norm_p95"]  = result["p95"]       / result["p95"].max()

    result["composite_score"] = (
        0.45 * result["norm_mean"] +
        0.30 * result["norm_freq"] +
        0.25 * result["norm_p95"]
    )
    result["severity"] = pd.cut(
        result["composite_score"],
        bins=[0, 0.33, 0.66, 1.01],
        labels=["Low", "Medium", "High"],
    )
    return result.sort_values("composite_score", ascending=False).reset_index(drop=True)


def plot_bottleneck_heatmap(
    bottlenecks: pd.DataFrame,
    save_path: Path | None = None,
    top_n: int = 10,
) -> None:
    top = bottlenecks.head(top_n).copy()
    heat_data = top.set_index("activity")[["norm_mean", "norm_freq", "norm_p95", "composite_score"]]
    heat_data.columns = ["Avg Duration", "Frequency", "P95 Duration", "Composite Score"]

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(
        heat_data,
        annot=True, fmt=".2f",
        cmap="YlOrRd",
        linewidths=0.5,
        ax=ax,
        cbar_kws={"label": "Normalised Score (0–1)"},
    )
    ax.set_title("Bottleneck Heatmap — Top Activities", fontsize=14, pad=15)
    ax.set_ylabel("")
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved → {save_path}")
    plt.show()