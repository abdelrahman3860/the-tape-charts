import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

countries = ["Guatemala", "Honduras", "Equatorial Guinea", "Liberia", "Burundi"]
payments = [15.2, 15.1, 7.5, 5.0, 4.0]

BG = "#0b0f14"; FG = "#f2f5f8"; GRID = "#2a3440"; ACC = "#ffb000"; MUTED = "#b8c2cc"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": FG, "axes.labelcolor": FG, "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": GRID})

fig, ax = plt.subplots(figsize=(16, 9), dpi=100, facecolor=BG)
fig.subplots_adjust(left=0.20, right=0.93, top=0.72, bottom=0.16)
ax.set_facecolor(BG)
for k in ("top", "right"):
    ax.spines[k].set_visible(False)
ax.grid(axis="x", color=GRID, lw=0.8)
ax.set_axisbelow(True)

y = list(range(len(countries)))[::-1]
ax.barh(y, payments, color=ACC, height=0.62)
ax.set_yticks(y)
ax.set_yticklabels(countries, fontsize=20, fontweight="bold")
ax.set_xlim(0, 20)
ax.set_xticks([0, 5, 10, 15, 20])
ax.set_xticklabels(["$0", "$5M", "$10M", "$15M", "$20M"], fontsize=15)
ax.tick_params(axis="y", length=0)
ax.set_xlabel("Payment to the foreign government", fontsize=16, labelpad=12)

for yi, v in zip(y, payments):
    ax.text(v + 0.35, yi, f"${v:.1f}M", va="center", ha="left", fontsize=20, fontweight="bold", color=FG)

fig.text(0.06, 0.95, "Millions paid to countries to take people", fontsize=32, fontweight="bold", color=FG, va="top")
fig.text(0.06, 0.885, "who are not their citizens", fontsize=32, fontweight="bold", color=FG, va="top")
fig.text(0.06, 0.80, "Five examples. Senate staff say these payments were once public, and are no longer listed.", fontsize=17, color=MUTED, va="top")

fig.text(0.06, 0.04, "Source: Senate Foreign Relations Committee Democrats, minority report update, Dec. 2026.\nPayments drawn from USAspending.gov records and The Washington Post.", fontsize=12, color="#8a96a3", va="bottom")
fig.text(0.93, 0.045, "The Tape", fontsize=22, fontweight="bold", color="#7d8b99", ha="right")

out = "/workspace/the-tape-charts/charts/2026-12-09-third-country-deportation-payments.png"
fig.savefig(out, facecolor=BG)
print("saved")
