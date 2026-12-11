import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("/workspace/the-tape-charts/snap_annual.csv")))
years = [int(r["fiscal_year"]) for r in rows]
people = [float(r["avg_participation_thousands"]) / 1000 for r in rows]

BG = "#0b0f14"; FG = "#f2f5f8"; GRID = "#2a3440"; ACC = "#4fc3f7"; GOLD = "#ffb000"; MUTED = "#b8c2cc"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": FG, "axes.labelcolor": FG,
                     "xtick.color": FG, "ytick.color": FG, "axes.edgecolor": GRID})

fig, ax = plt.subplots(figsize=(16, 9), dpi=100, facecolor=BG)
fig.subplots_adjust(left=0.08, right=0.95, top=0.74, bottom=0.15)
ax.set_facecolor(BG)
for k in ("top", "right"):
    ax.spines[k].set_visible(False)
ax.grid(axis="y", color=GRID, lw=0.8)
ax.set_axisbelow(True)

ax.fill_between(years, people, color=ACC, alpha=0.18)
ax.plot(years, people, color=ACC, lw=3.2)
ax.set_xlim(1969, 2028)
ax.set_ylim(0, 56)
ax.set_xticks([1970, 1980, 1990, 2000, 2010, 2020, 2025])
ax.tick_params(labelsize=16)
ax.set_ylabel("Millions of people, monthly average", fontsize=16, labelpad=10)

peak_i = max(range(len(people)), key=lambda i: people[i])
ax.scatter([years[peak_i]], [people[peak_i]], s=90, color=FG, zorder=5)
ax.annotate(f"Peak: {people[peak_i]:.1f} million\nin {years[peak_i]}", xy=(years[peak_i], people[peak_i]),
            xytext=(years[peak_i] - 13, 51), fontsize=17, color=FG,
            arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.5))

ax.scatter([years[-1]], [people[-1]], s=160, color=GOLD, zorder=6)
ax.annotate(f"{people[-1]:.1f} million in 2025\nAbout $189 a month each",
            xy=(years[-1], people[-1]), xytext=(2013.2, 24),
            fontsize=19, fontweight="bold", color=GOLD,
            arrowprops=dict(arrowstyle="->", color=GOLD, lw=2))

fig.text(0.06, 0.955, "About 42 million people get food aid each month", fontsize=34, fontweight="bold", color=FG, va="top")
fig.text(0.06, 0.885, "The House voted 376-43 to delay a SNAP cost shift to states by 2 years", fontsize=21, color=GOLD, va="top")
fig.text(0.06, 0.835, "SNAP is the grocery help program. The Senate still has to vote. Fiscal years shown.", fontsize=16, color=MUTED, va="top")

fig.text(0.06, 0.035, "Source: USDA Food and Nutrition Service, SNAP participation and costs, annual summary (data as of Dec. 11, 2026).\nVote and delay: Associated Press and Bloomberg Government, Dec. 11, 2026.",
         fontsize=12, color="#8a96a3", va="bottom")
fig.text(0.95, 0.04, "The Tape", fontsize=22, fontweight="bold", color="#7d8b99", ha="right")

out = "/workspace/the-tape-charts/charts/2026-12-11-farm-bill-snap-delay.png"
fig.savefig(out, facecolor=BG)
print("saved", out)
