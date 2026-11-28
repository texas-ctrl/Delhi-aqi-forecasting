"""Build the three paper figures from the latest saved project outputs.

Run after Notebook 03 so its chronological replay scores and REV figure are current.
"""

from pathlib import Path
import shutil

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "paper_figures"
OUT.mkdir(exist_ok=True)


# Figure 1: exact-endpoint AQI state transitions.
daily = pd.read_csv(
    ROOT / "processed_data" / "daily_4pm_winter_labels.csv",
    index_col=0,
    parse_dates=True,
)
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
        text_color = "white" if row_share[i, j] >= 55 else "black"
        ax.text(j, i, f"{counts[i, j]}\n{row_share[i, j]:.1f}% of row",
                ha="center", va="center", color=text_color, fontsize=13, fontweight="bold")
fig.colorbar(im, ax=ax, label="Share within starting-AQI group (%)")
fig.savefig(OUT / "fig01_aqi_transition_matrix.png", dpi=300, bbox_inches="tight")
plt.close(fig)


# Figure 2: evaluate alerts using the chronological 2025–26 replay scores.
replay = pd.read_csv(ROOT / "app_data" / "daily_winter.csv", index_col=0, parse_dates=True)
test = replay[replay["season"].eq(2025)]
panels = [
    ("Exact +48 h", "risk_exact", "AQI_at_plus_48h", 0.3, 301),
    ("Any hour within +48 h", "risk_any", "reached_301_any_hour", 0.4, 1),
]

fig, axes = plt.subplots(1, 2, figsize=(10.8, 5.2), sharey=False, constrained_layout=True)
for ax, (title, risk_col, outcome_col, cutoff, threshold) in zip(axes, panels):
    eligible = test["AQI"].lt(301) & test[risk_col].notna() & test[outcome_col].notna()
    part = test.loc[eligible].copy()
    if outcome_col == "AQI_at_plus_48h":
        actual = part[outcome_col].ge(threshold)
    else:
        actual = part[outcome_col].eq(1)
    alerts = [part[risk_col].ge(cutoff), part["AQI"].ge(250)]
    names = [f"Model (p ≥ {cutoff})", "AQI ≥ 250 rule"]
    caught = [int((alert & actual).sum()) for alert in alerts]
    false_alarms = [int((alert & ~actual).sum()) for alert in alerts]
    positives = int(actual.sum())
    expected = (14, 13, 19) if outcome_col == "AQI_at_plus_48h" else (16, 15, 23)
    if (caught[0], caught[1], positives) != expected:
        raise ValueError(
            f"Unexpected current {title} counts: caught={caught}, positives={positives}; "
            f"expected={expected}. Check Notebook 03 outputs before using these figures."
        )

    y = np.arange(2)
    ax.barh(y, caught, color=["#6f263d", "#777777"], height=0.58)
    ax.set_yticks(y, names)
    ax.invert_yaxis()
    ax.set_xlim(0, max(positives, max(caught)) + 3)
    ax.set_xlabel("Positive forecast days caught")
    ax.set_title(title)
    ax.grid(axis="x", alpha=0.22)
    for i, (hit, fa) in enumerate(zip(caught, false_alarms)):
        ax.text(hit + 0.15, i, f"{hit}/{positives} caught; {fa} false alarms", va="center", fontsize=9)
    ax.text(0.02, -0.20, f"{len(part)} eligible days", transform=ax.transAxes, fontsize=9)
fig.suptitle("2025–26 retrospective evaluation: fixed alert rules", fontsize=14, fontweight="bold")
fig.savefig(OUT / "fig02_holdout_alert_comparison.png", dpi=300, bbox_inches="tight")
plt.close(fig)


# Figure 3 is made directly by Notebook 03 from chronological predictions.
rev_source = ROOT / "results" / "rev_curves.png"
if not rev_source.exists():
    raise FileNotFoundError("Run Notebook 03 first to create results/rev_curves.png")
shutil.copy2(rev_source, OUT / "fig03_locked_relative_value.png")

print(f"Saved current paper figures to {OUT}")
print("Transition counts (start low/high by future low/high):")
print(matrix.to_string())
print("2025–26 alert counts checked against expected current results.")
