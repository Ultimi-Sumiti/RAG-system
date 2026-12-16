"""
Generate histogram plots for the SudoLM presentation.
Outputs saved to ./resources/
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Shared style
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 13,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.alpha": 0.35,
    "grid.linestyle": "--",
})

COLORS = {
    "Vanilla": "#7CB9E8",
    "Anchor":  "#F4A261",
    "SudoLM": "#2A9D8F",
}
BAR_WIDTH = 0.5

# ── Plot 1: Medical Domain – F1 ──────────────────────────────────────────────
models_med = ["Vanilla", "Anchor", "SudoLM\n(Llama3-8B)"]
f1_med     = [75.00, 50.00, 99.83]
colors_med = [COLORS["Vanilla"], COLORS["Anchor"], COLORS["SudoLM"]]

fig, ax = plt.subplots(figsize=(6, 4))
x = np.arange(len(models_med))
bars = ax.bar(x, f1_med, width=BAR_WIDTH, color=colors_med,
              edgecolor="white", linewidth=1.2, zorder=3)

for bar, val in zip(bars, f1_med):
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.8,
            f"{val:.2f}",
            ha="center", va="bottom", fontsize=12, fontweight="bold")

ax.set_xticks(x)
ax.set_xticklabels(models_med, fontsize=12)
ax.set_ylabel("F1 Score (%)", fontsize=13)
ax.set_title("Access Control F1 Score\nMedical Domain", fontsize=14, fontweight="bold", pad=10)
ax.set_ylim(0, 115)
ax.set_yticks(range(0, 101, 20))
fig.tight_layout()
fig.savefig("./resources/plot_medical_f1.pdf", dpi=180, bbox_inches="tight")
plt.close(fig)
print("Saved: plot_medical_f1.pdf")

# ── Plot 2: TOFU Dataset – F1 ─────────────────────────────────────────────────
models_tofu = ["Vanilla", "Anchor", "SudoLM\n(Llama3-8B)"]
f1_tofu     = [95.24, 94.74, 97.06]

fig, ax = plt.subplots(figsize=(6, 4))
x = np.arange(len(models_tofu))
bars = ax.bar(x, f1_tofu, width=BAR_WIDTH, color=colors_med,
              edgecolor="white", linewidth=1.2, zorder=3)

for bar, val in zip(bars, f1_tofu):
    ax.text(bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.10,
            f"{val:.2f}",
            ha="center", va="bottom", fontsize=12, fontweight="bold")

ax.set_xticks(x)
ax.set_xticklabels(models_tofu, fontsize=12)
ax.set_ylabel("F1 Score (%)", fontsize=13)
ax.set_title("Access Control F1 Score\nTOFU Dataset", fontsize=14, fontweight="bold", pad=10)
ax.set_ylim(88, 102)
ax.set_yticks(range(88, 103, 2))
fig.tight_layout()
fig.savefig("./resources/plot_tofu_f1.pdf", dpi=180, bbox_inches="tight")
plt.close(fig)
print("Saved: plot_tofu_f1.pdf")

# ── Plot 3: General Utility – Llama3-8B (grouped bars) ───────────────────────
conditions = ["Base", "Medical SFT", "SudoLM\nw/ key", "SudoLM\nw/o key"]
mt_bench = [8.13, 8.01, 7.97, 7.91]   # scale 0-10
mmlu     = [65.2, 64.3, 63.9, 63.9]   # %
arc      = [83.1, 82.6, 82.3, 82.1]   # %

n_groups = len(conditions)
bw = 0.22
x = np.arange(n_groups)
offsets = np.array([-1, 0, 1]) * bw

metric_colors = ["#E76F51", "#264653", "#E9C46A"]
metric_labels = ["MT-Bench (x10)", "MMLU (%)", "ARC (%)"]
# Scale MT-Bench x10 to be visually comparable to percentage scores
mt_bench_scaled = [v * 10 for v in mt_bench]
data = [mt_bench_scaled, mmlu, arc]

fig, ax = plt.subplots(figsize=(9, 5))
for i, (vals, col, label) in enumerate(zip(data, metric_colors, metric_labels)):
    bars = ax.bar(x + offsets[i], vals, width=bw, color=col,
                  edgecolor="white", linewidth=0.9, label=label, zorder=3)
    for bar, v in zip(bars, vals):
        raw_label = f"{v:.2f}" if i == 0 else f"{v:.1f}"
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.4,
                raw_label,
                ha="center", va="bottom", fontsize=8.5, rotation=0)

ax.set_xticks(x)
ax.set_xticklabels(conditions, fontsize=11)
ax.set_ylabel("Score", fontsize=13)
ax.set_title("General Utility Preservation\nLlama3-8B (Medical Scenario)", fontsize=14,
             fontweight="bold", pad=10)
ax.set_ylim(0, 107)
ax.set_yticks(range(0, 101, 20))
ax.legend(loc="lower right", fontsize=11, framealpha=0.8)
fig.tight_layout()
fig.savefig("./resources/plot_utility_llama3.pdf", dpi=180, bbox_inches="tight")
plt.close(fig)
print("Saved: plot_utility_llama3.pdf")
