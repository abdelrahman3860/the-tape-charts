
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({"font.family": "DejaVu Sans"})
fig = plt.figure(figsize=(16, 9), dpi=100)
fig.patch.set_facecolor("#0d1117")
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1600); ax.set_ylim(900, 0); ax.axis("off")
ax.text(50, 68, "The week ahead: Dec 28 to Jan 1", color="white", fontsize=42, fontweight="bold", va="center")
ax.text(50, 124, "Last week of 2026. Fed notes Wednesday, raises kick in Friday. Times are Pacific (PT).", color="#cfd8dc", fontsize=22, va="center")
days = [
 ("MON 28", [("8:30 AM", ["Gov't sells", "2-year bonds"]), ("10:00 AM", ["Gov't sells", "5-year bonds"])]),
 ("TUE 29", [("6:00 AM", ["Home prices", "(Case-Shiller,", "October)"]), ("10:00 AM", ["Gov't sells", "7-year bonds"])]),
 ("WED 30", [("11:00 AM", ["Fed releases", "notes from its", "Dec. 9 rate hike", "(FOMC minutes)"])]),
 ("THU 31", [("5:30 AM", ["Weekly jobless", "claims"]), ("All day", ["Last trading", "day of 2026"]), ("Deadline", ["Military bonus &", "special pay power", "runs out"])]),
 ("FRI 1", [("All day", ["Markets closed"]), ("New rates", ["Social Security", "+3.6%", "16 states raise", "minimum wage"])]),
]
w = 290; gap = 12; x0 = 50
hl = {"WED 30": "#f9a825", "FRI 1": "#66bb6a", "THU 31": "#ef5350"}
for i, (d, items) in enumerate(days):
    x = x0 + i * (w + gap)
    col = hl.get(d, "#42a5f5")
    ax.add_patch(FancyBboxPatch((x, 170), w, 600, boxstyle="round,pad=0,rounding_size=18", fc="#161b22", ec=col, lw=3))
    ax.add_patch(FancyBboxPatch((x, 170), w, 78, boxstyle="round,pad=0,rounding_size=18", fc=col, ec=col))
    ax.text(x + w/2, 209, d, color="#0d1117", fontsize=30, fontweight="bold", ha="center", va="center")
    y = 278
    for t, lines in items:
        if t:
            ax.text(x + 18, y, t, color=col, fontsize=20, fontweight="bold", va="top"); y += 34
        for l in lines:
            ax.text(x + 18, y, l, color="white", fontsize=21, va="top"); y += 33
        y += 26
ax.text(50, 812, "Yellow = the Fed.   Red = Congress deadline.   Green = new year changes.", color="#cfd8dc", fontsize=19)
ax.text(50, 862, "Source: Federal Reserve, U.S. Treasury, S&P Dow Jones Indices, Labor Dept., NYSE, SSA, Polsinelli (state wage laws). As of Dec 27, 2026.", color="#9e9e9e", fontsize=15)
ax.text(1550, 812, "The Tape", color="white", alpha=0.6, fontsize=28, fontweight="bold", ha="right")
fig.savefig("/workspace/the-tape-charts/charts/2026-12-27-week-ahead.png", dpi=100, facecolor=fig.get_facecolor())
