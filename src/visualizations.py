"""
Reusable chart functions for scenario analysis outputs.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SCENARIO_COLORS = {
    "S1_High_Emissions": "#d73027",
    "S2_Moderate_Transition": "#fdae61",
    "S3_Low_Emissions": "#1a9850",
}


def plot_scenario_fan(summaries: dict, metric_name: str, title: str = "", ylabel: str = "Value", ax=None):
    """Fan chart comparing P10/P50/P90 bands across scenarios."""
    if ax is None:
        _, ax = plt.subplots(figsize=(10, 5))
    for scenario, df in summaries.items():
        color = SCENARIO_COLORS.get(scenario, "steelblue")
        ax.plot(df["year"], df["P50"], color=color, linewidth=2, label=scenario.replace("_", " "))
        ax.fill_between(df["year"], df["P10"], df["P90"], color=color, alpha=0.15)
    ax.set_title(title or f"{metric_name} - Scenario Fan Chart", fontsize=13, fontweight="bold")
    ax.set_xlabel("Years from baseline")
    ax.set_ylabel(ylabel)
    ax.legend(framealpha=0.9)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    return ax


def plot_risk_heatmap(risk_matrix: pd.DataFrame, title: str = "Climate Risk Index by Business Unit"):
    """Heatmap of composite risk scores: rows = business units, cols = scenarios."""
    import seaborn as sns
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.heatmap(risk_matrix, annot=True, fmt=".1f", cmap="RdYlGn_r", vmin=0, vmax=10,
                linewidths=0.5, ax=ax, cbar_kws={"label": "Risk Score (0-10)"})
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Scenario")
    ax.set_ylabel("Business Unit")
    plt.tight_layout()
    return fig


def plot_esg_compliance(compliance_df: pd.DataFrame, title: str = "ESG Compliance Gap"):
    """Bar chart of actual vs. target for each ESG metric."""
    fig, ax = plt.subplots(figsize=(9, 4))
    x = np.arange(len(compliance_df))
    width = 0.35
    ax.bar(x - width / 2, compliance_df["actual"], width, label="Actual", color="#4472C4")
    ax.bar(x + width / 2, compliance_df["target"], width, label="Target", color="#ED7D31")
    ax.set_xticks(x)
    ax.set_xticklabels(compliance_df["metric"], rotation=20, ha="right")
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_ylabel("Metric Value")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    return fig
