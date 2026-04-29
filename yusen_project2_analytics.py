"""
Yusen Logistics Canada — Project 2
HS Tariff Classification Audit: Auto Parts & Machinery — MFN vs. CPTPP (Japan)
Chart Pair C | Seed 1039
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

rng = np.random.default_rng(1039)
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")

chapters = ["Ch.87 Auto Parts", "Ch.84 Machinery", "Ch.85 Electrical",
            "Ch.40 Rubber/Parts", "Ch.72 Steel", "Ch.90 Instruments",
            "Ch.73 Steel Fab", "Ch.39 Plastics"]
volumes  = [2150, 1380, 1020, 760, 520, 410, 340, 280]
colors   = [NAVY if v >= 1020 else SLATE for v in volumes]

mfn   = [6.1, 3.0, 5.5, 2.5, 2.5, 2.5, 2.0, 5.5]
cptpp = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
labels_short = ["Ch.87","Ch.84","Ch.85","Ch.40","Ch.72","Ch.90","Ch.73","Ch.39"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in (ax1, ax2): ax.set_facecolor(LGREY)

y_pos = range(len(chapters))
ax1.barh(y_pos, volumes, color=colors, edgecolor='white', linewidth=0.5)
ax1.set_yticks(y_pos)
ax1.set_yticklabels(chapters, fontsize=8)
ax1.set_xlabel("Annual Shipment Count", fontsize=8)
ax1.set_title("Top HS Chapters by Annual Volume", fontsize=10, color=NAVY, fontweight='bold')
ax1.axvline(x=1020, color=AMBER, linestyle='--', linewidth=1, alpha=0.7)
ax1.text(1060, 2.0, "Priority\nChapters", fontsize=7, color=AMBER)
for i, v in enumerate(volumes):
    ax1.text(v + 15, i, str(v), va='center', fontsize=7, color=NAVY)

x = np.arange(len(labels_short))
w = 0.35
ax2.bar(x - w/2, mfn,   w, label="MFN Rate %",    color=NAVY, edgecolor='white')
ax2.bar(x + w/2, cptpp, w, label="CPTPP Rate %",  color=TEAL, edgecolor='white')
ax2.set_xticks(x)
ax2.set_xticklabels(labels_short, fontsize=8)
ax2.set_ylabel("Duty Rate (%)", fontsize=8)
ax2.set_title("MFN vs. CPTPP Preferential Duty Rates", fontsize=10, color=NAVY, fontweight='bold')
ax2.legend(fontsize=8)
ax2.annotate("Ch.87: 6.1% MFN -> 0% CPTPP\nHighest absolute saving\nin auto parts portfolio",
             xy=(0, 0.1), xytext=(1.5, 4.0),
             arrowprops=dict(arrowstyle='->', color=RED), fontsize=7, color=RED,
             bbox=dict(boxstyle='round,pad=0.3', fc='white', ec=RED, alpha=0.8))

for ax in (ax1, ax2):
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("Saved:", out)
