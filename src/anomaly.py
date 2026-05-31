"""Anomaly flagging: outlier cases by total end-to-end duration."""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from pathlib import Path


def flag_anomalies(df: pd.DataFrame, z_threshold: float = 2.5) -> pd.DataFrame:
    case_summary = (
        df.groupby("case_id")
        .agg(
            total_duration=("duration_minutes", "sum"),
            event_count=("activity", "count"),
            start_time=("timestamp", "min"),
            end_time=("timestamp", "max"),
            status=("status", lambda x: x.mode()[0] if not x.empty else "Unknown"),
        )
        .reset_index()
    )

    case_summary["z_score"] = stats.zscore(case_summary["total_duration"])
    case_summary["is_anomaly"] = case_summary["z_score"].abs() > z_threshold
    return case_summary.sort_values("z_score", ascending=False).reset_index(drop=True)


def plot_anomaly_scatter(
    case_summary: pd.DataFrame,
    save_path: Path | None = None,
) -> None:
    normal = case_summary[~case_summary["is_anomaly"]]
    anomalous = case_summary[case_summary["is_anomaly"]]

    fig, axes = plt.subplots(1, 2, figsize=(16, 5))

    ax = axes[0]
    ax.scatter(
        normal["event_count"],
        normal["total_duration"],
        c="#01696f",
        alpha=0.5,
        s=30,
        label="Normal"
    )
    ax.scatter(
        anomalous["event_count"],
        anomalous["total_duration"],
        c="#a12c7b",
        alpha=0.9,
        s=80,
        marker="X",
        label="Anomaly"
    )
    ax.set_xlabel("Event Count per Case")
    ax.set_ylabel("Total Duration (minutes)")
    ax.set_title("Case Duration vs. Event Count")
    ax.legend()

    ax2 = axes[1]
    ax2.hist(normal["total_duration"], bins=40, color="#01696f", alpha=0.7, label="Normal")
    ax2.hist(anomalous["total_duration"], bins=10, color="#a12c7b", alpha=0.9, label="Anomaly")
    ax2.set_xlabel("Total Case Duration (minutes)")
    ax2.set_ylabel("Count")
    ax2.set_title("Distribution of Case Duration")
    ax2.legend()

    fig.suptitle("Anomaly Detection — Outlier Cases by Duration", fontsize=14, y=1.02)
    fig.tight_layout()

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved → {save_path}")
    plt.show()