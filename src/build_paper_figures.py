"""Build paper figures from the refreshed notebook outputs.

Run after Notebook 03. The 2025–26 held-out split is included; prior inspection
of its results means it is not an unseen or prospective evaluation.
"""

from pathlib import Path
import shutil

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "paper_figures"
OUT.mkdir(exist_ok=True)

# Figure 1: exact-endpoint AQI state transitions across all included winters.
daily = pd.read_csv(
    ROOT / "processed_data" / "daily_4pm_winter_labels.csv",
    index_col=0,
    parse_dates=True,
)
if daily["season"].max() != 2025 or len(daily) != 962:
    raise ValueError("Expected 962 daily origins through winter 2025–26")
known = daily["AQI"].notna() & daily["AQI_at_plus_48h"].notna()
state = pd.DataFrame(index=daily.index[known])
state["start_high"] = daily.loc[known, "AQI"].ge(301)
state["future_high"] = daily.loc[known, "AQI_at_plus_48h"].ge(301)
matrix = pd.crosstab(state["start_high"], state["future_high"]).reindex(
    index=[False, True], columns=[False, True], fill_value=0
)
counts = matrix.to_numpy()
row_share = counts / counts.sum(axis=1, keepdims=True) * 100

fig, ax = plt.subplots(figsize=(8.6, 6.6), constrained_layout=True)
im = ax.imshow(row_share, cmap="Blues", vmin=0, vmax=100)
ax.set_xticks([0, 1], ["Below 301", "301 or higher"])
ax.set_yticks([0, 1], ["Below 301", "301 or higher"])
ax.set_xlabel("AQI at exactly +48 h")
ax.set_ylabel("AQI at 4 PM forecast origin")
ax.set_title(f"Delhi AQI state transitions at +48 h (n={len(state)})")
for i in range(2):
    for j in range(2):
        color = "white" if row_share[i, j] >= 55 else "black"
        ax.text(j, i, f"{counts[i, j]}\n{row_share[i, j]:.1f}% of row",
                ha="center", va="center", color=color, fontsize=13, fontweight="bold")
fig.colorbar(im, ax=ax, label="Share within starting-AQI group (%)")
fig.savefig(OUT / "fig01_aqi_transition_matrix.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# Figure 2: compare fixed alert cutoffs on held-out winter 2025–26.
replay = pd.read_csv(ROOT / "app_data" / "daily_winter.csv", parse_dates=["Timestamp"])
holdout = replay.loc[replay["season"].eq(2025)].copy()

def confusion_counts(frame, target, eligible, prediction):
    eligible = eligible & frame[target].notna() & prediction.notna()
    y = frame.loc[eligible, target].astype(int)
    pred = prediction.loc[eligible].astype(int)
    return [
        int(((pred == 1) & (y == 1)).sum()),
        int(((pred == 1) & (y == 0)).sum()),
        int(((pred == 0) & (y == 1)).sum()),
    ]

holdout["exact_label"] = np.where(
    holdout["AQI"].notna() & holdout["AQI_at_plus_48h"].notna() & holdout["AQI"].lt(301),
    holdout["AQI_at_plus_48h"].ge(301).astype(float), np.nan,
)
holdout["any_label"] = holdout["reached_301_any_hour"]
eligible_start = holdout["AQI"].lt(301)
exact_model = confusion_counts(
    holdout, "exact_label", eligible_start & holdout["risk_exact"].notna(), holdout["risk_exact"].ge(0.3)
)
exact_rule = confusion_counts(
    holdout, "exact_label", eligible_start & holdout["risk_exact"].notna(), holdout["AQI"].ge(250)
)
any_model = confusion_counts(
    holdout, "any_label", eligible_start & holdout["risk_any"].notna(), holdout["risk_any"].ge(0.4)
)
any_rule = confusion_counts(
    holdout, "any_label", eligible_start & holdout["risk_any"].notna(), holdout["AQI"].ge(250)
)
expected = ([13, 6, 6], [13, 6, 6], [16, 2, 7], [15, 4, 8])
observed = (exact_model, exact_rule, any_model, any_rule)
if observed != expected:
    raise ValueError(f"Holdout alert counts changed: {observed}; review notebook outputs")

fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.8), constrained_layout=True, sharey=True)
labels = ["Caught high days", "False alarms", "Missed high days"]
colors = ["#7A2338", "#C09A59", "#777777"]
for ax, title, pair in zip(
    axes,
    ["Exact AQI at +48 h", "Any high hour within +48 h"],
    [(exact_model, exact_rule), (any_model, any_rule)],
):
    x = np.arange(len(labels))
    width = 0.36
    ax.bar(x - width / 2, pair[0], width, label="Model", color="#7A2338")
    ax.bar(x + width / 2, pair[1], width, label="AQI ≥250 rule", color="#C09A59")
    ax.set_xticks(x, labels, rotation=12, ha="right")
    ax.set_title(title)
    ax.grid(axis="y", alpha=0.2)
    for bars in ax.containers:
        ax.bar_label(bars, padding=2)
axes[0].set_ylabel("Forecast days (n=28)")
axes[1].legend(frameon=False)
fig.suptitle("2025–26 held-out winter: fixed alert rules")
fig.savefig(OUT / "fig02_holdout_alert_comparison.png", dpi=300, bbox_inches="tight")
fig.savefig(OUT / "fig02_holdout_alert_comparison.svg", bbox_inches="tight")
plt.close(fig)

# Figure 3: decision value using chronological development predictions only.
rev_source = ROOT / "results" / "rev_curves.png"
if not rev_source.exists():
    raise FileNotFoundError("Run Notebook 03 first to create results/rev_curves.png")
shutil.copy2(rev_source, OUT / "fig03_locked_relative_value.png")

old_numbering = OUT / "fig02_locked_relative_value.png"
if old_numbering.exists():
    old_numbering.unlink()

print(f"Saved current paper figures to {OUT}")
print("Transition counts (start low/high by future low/high):")
print(matrix.to_string())
print("Held-out alert confusion counts (TP, FP, FN):", observed)
