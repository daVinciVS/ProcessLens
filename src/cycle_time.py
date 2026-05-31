"""Cycle time distribution analysis per activity."""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


def get_activity_stats(df: pd.DataFrame) -> pd.DataFrame:
    stats = (
        df.groupby("activity")["duration_minutes"]
        .agg(
            count="count",
            mean="mean",
            median="median",
            std="std",
            p95=lambda x: x.quantile(0.95),
            max="max",
        )
        .reset_index()
    )
    stats["std"] = stats["std"].fillna(0)

    raw_score = stats["mean"] * stats["count"]
    stats["bottleneck_score"] = (raw_score - raw_score.min()) / (raw_score.max() - raw_score.min() + 1e-9)
    stats = stats.sort_values("bottleneck_score", ascending=False).reset_index(drop=True)
    return stats


def plot_cycle_time_distribution(
    df: pd.DataFrame,
    save_path: Path | None = None,
    top_n: int = 8,
) -> None:
    top_activities = (
        df.groupby("activity")["duration_minutes"].mean().nlargest(top_n).index.tolist()
    )
    sub = df[df["activity"].isin(top_activities)].copy()

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    order = sub.groupby("activity")["duration_minutes"].median().sort_values(ascending=False).index
    sns.boxplot(
        data=sub, y="activity", x="duration_minutes",
        order=order, palette="YlOrRd", ax=axes[0],
    )
    axes[0].set_title("Cycle Time Distribution (Box)", fontsize=13)
    axes[0].set_xlabel("Duration (minutes)")
    axes[0].set_ylabel("")

    sns.violinplot(
        data=sub, y="activity", x="duration_minutes",
        order=order, palette="Blues", inner="box", ax=axes[1],
    )
    axes[1].set_title("Cycle Time Distribution (Violin)", fontsize=13)
    axes[1].set_xlabel("Duration (minutes)")
    axes[1].set_ylabel("")

    fig.suptitle(f"Top {top_n} Activities by Mean Duration", fontsize=15, y=1.02)
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved → {save_path}")
    plt.show()