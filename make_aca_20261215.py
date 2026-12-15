
import csv, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
rows = list(csv.reader(open("/workspace/tape-growth/explainer/aca/kff_benchmark_change.csv"), delimiter="\t"))
years = [int(y) for y in rows[0][1:]]
vals = [int(v.replace("%", "")) for v in rows[1][1:]]
print(list(zip(years, vals)))
plt.rcParams.update({"font.family": "DejaVu Sans"})
fig, ax = plt.subplots(figsize=(16, 9), dpi=100)
fig.patch.set_facecolor("#0d1117"); ax.set_facecolor("#0d1117")
cols = ["#ffb300" if y >= 2026 else ("#ef5350" if v > 0 else "#66bb6a") for y, v in zip(years, vals)]
bars = ax.bar([str(y) for y in years], vals, color=cols, width=0.68)
for b, v, y in zip(bars, vals, years):
    label = f"{v:+d}%" if v else "0%"
    ax.text(b.get_x() + b.get_width()/2, v + 1.2 if v >= 0 else v - 3.2, label, ha="center",
            color="white", fontsize=24, fontweight="bold" if y >= 2026 else "normal")
ax.axhline(0, color="white", lw=2)
ax.set_ylim(-10, 52)
ax.annotate("Extra help paying\npremiums ended\nafter 2025", xy=(10.75, 30.5), xytext=(8.3, 43),
            color="#ffb300", fontsize=22, fontweight="bold", ha="center",
            arrowprops=dict(arrowstyle="->", color="#ffb300", lw=2.5))
pass
fig.suptitle("Health plan prices: two big jumps in a row", color="white", fontsize=40, fontweight="bold", x=0.05, ha="left", y=0.96)
ax.set_title("Yearly change in the average 'benchmark' Obamacare (ACA) plan price, before any help paying.", color="#cfd8dc", fontsize=21, loc="left", pad=16)
ax.tick_params(colors="white", labelsize=22)
ax.tick_params(axis="y", labelsize=20)
for s in ax.spines.values(): s.set_visible(False)
ax.grid(axis="y", color="#30363d", lw=1)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f"{v:+.0f}%" if v else "0%"))
fig.text(0.05, 0.065, "For a 40-year-old, the average benchmark price went from $497 a month (2025) to $624 (2026) to $703 (2027).", color="#e0e0e0", fontsize=19)
fig.text(0.05, 0.025, "Source: KFF analysis of HealthCare.gov, state rate filings and state data. Chart as of Dec. 15, 2026.", color="#9e9e9e", fontsize=16)
fig.text(0.95, 0.025, "The Tape", color="white", alpha=0.6, fontsize=26, fontweight="bold", ha="right")
fig.subplots_adjust(left=0.07, right=0.97, top=0.83, bottom=0.16)
fig.savefig("/workspace/the-tape-charts/charts/2026-12-15-aca-premiums-2027.png", dpi=100, facecolor=fig.get_facecolor())
import random
mins = [m for m in range(8*60+35, 10*60+6) if m % 15 != 0]
t = random.choice(mins)
print("TIME", f"{t//60:02d}:{t%60:02d}")

