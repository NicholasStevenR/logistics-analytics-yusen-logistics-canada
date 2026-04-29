"""
Yusen Logistics Canada — Project 1
Incoterms 2020 Portfolio Mix & CPT Growth — Japan-Canada Lane Analysis
Chart Pair E | Seed 1038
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

rng = np.random.default_rng(1038)
out = os.path.join(os.path.dirname(__file__), "chart_p1.png")
months = np.arange(1, 25)

labels     = ["CPT", "FOB", "DAP", "CIF", "DDP"]
sizes      = [28, 26, 22, 16, 8]
pie_colors = [NAVY, TEAL, AMBER, SLATE, RED]

base  = np.array([10, 9, 8, 6, 3])
trend = np.array([2.2/23, 0.0, 0.0, 0.0, 0.0])
stacks = {lbl: base[i] + trend[i] * months for i, lbl in enumerate(labels)}

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
for ax in (ax1, ax2): ax.set_facecolor(LGREY)

wedges, texts, autotexts = ax1.pie(sizes, labels=labels, colors=pie_colors,
                                    autopct='%1.0f%%', startangle=140,
                                    textprops={'fontsize': 9})
for at in autotexts: at.set_fontsize(8)
ax1.set_title("Incoterms 2020 Portfolio Mix", fontsize=10, color=NAVY, fontweight='bold')
ax1.annotate("CPT dominant: Japanese\nexporters retain freight\ncontrol to named destination",
             xy=(0.55, 0.55), xytext=(0.58, 0.75),
             fontsize=7, color=NAVY,
             bbox=dict(boxstyle='round,pad=0.3', fc='white', ec=NAVY, alpha=0.8),
             xycoords='axes fraction', textcoords='axes fraction')

bottom = np.zeros(24)
for i, lbl in enumerate(labels):
    vals = stacks[lbl]
    ax2.fill_between(months, bottom, bottom + vals, alpha=0.82,
                      color=pie_colors[i], label=lbl)
    bottom = bottom + vals

ax2.set_ylabel("Shipment Volume (Units)", fontsize=8)
ax2.set_xlabel("Month", fontsize=8)
ax2.set_title("Incoterms Volume by Month (Stacked)", fontsize=10, color=NAVY, fontweight='bold')
ax2.legend(fontsize=8, loc='upper left')
ax2.annotate("CPT +2.2 units/month\nJapan auto & tech\nexporters expanding",
             xy=(18, 28), xytext=(12, 42),
             arrowprops=dict(arrowstyle='->', color=NAVY), fontsize=7, color=NAVY,
             bbox=dict(boxstyle='round,pad=0.3', fc='white', ec=NAVY, alpha=0.8))
ax2.set_xticks(np.arange(1, 25, 2))
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig(out, dpi=150, bbox_inches='tight', facecolor=LGREY)
plt.close()
print("Saved:", out)
